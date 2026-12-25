import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import run
from keymap import keyboard

w = run.encode(Path("relaypress.txt").read_text())


def inputs():
    from arcpass import passage

    yield "route", w
    for h in (1, 2, 3):
        yield f"passage {h}", passage(7440, h)[: 2 * 10856]
    for start, actions in [
        (
            1624,
            [
                "rjo . ujo",
                "rjo ujo",
                "rijko . e ujo",
                "rijko . e u",
                "rijko . e ljo",
                "rijko . e djo",
            ],
        ),
        (1627, ["rjo .", "rjo rjo"]),
        (2052, ["r rjo", "rjo r rjo"]),
        (4311, ["l", "ljo"]),
        (1172, ["rjo"]),
    ]:
        for action in actions:
            yield f"{start} {action}", w[: 2 * start] + run.encode(action)


def main():
    with tempfile.TemporaryDirectory(dir=".local") as temp:
        folder = Path(temp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        f = folder / "src/game/player/mod.rs"
        s = f.read_text()
        for old, why in [
            (
                "if !state.control_flags.control_enabled() {\n            self.booster_switch = BoosterSwitch::None;",
                "control",
            ),
            (
                "if self.flags.hit_bottom_wall() || self.flags.hit_right_slope() || self.flags.hit_left_slope() {\n            self.booster_switch = BoosterSwitch::None;",
                "ground",
            ),
            (
                "if state.settings.infinite_booster || self.equip.has_booster_2_0() {\n                        if self.controller.move_up() {",
                "trigger",
            ),
            (
                "match self.booster_switch {\n                    BoosterSwitch::Left | BoosterSwitch::Right => self.vel_x /= 2,",
                "release",
            ),
        ]:
            assert s.count(old) == 1
            line = (
                'if self.booster_switch != BoosterSwitch::None { println!("EXIT '
                + why
                + ' {:?} {} {} {} {} {}",self.booster_switch,self.vel_x,self.vel_y,self.booster_fuel,self.shock_counter,self.controller.jump()); }'
            )
            new = (
                line + "\n" + old
                if why == "release"
                else old.replace("{", "{\n" + line, 1)
            )
            s = s.replace(old, new)
        s = s.replace(
            "#[derive(PartialEq, Eq, Copy, Clone)]\nenum BoosterSwitch",
            "#[derive(Debug, PartialEq, Eq, Copy, Clone)]\nenum BoosterSwitch",
        )
        f.write_text(s)
        f = folder / "src/game/weapon/mod.rs"
        s = f.read_text()
        old = "self.refire_timer = self.refire_timer.saturating_sub(1);"
        assert s.count(old) == 1
        f.write_text(
            s.replace(
                old,
                'if self.wtype == WeaponType::SuperMissileLauncher { println!("REFIRE {} {} {}",self.refire_timer,self.ammo,player.controller.trigger_shoot()); }\n'
                + old,
            )
        )
        subprocess.run(
            [
                Path.home() / ".cargo/bin/cargo",
                "build",
                "--offline",
                "--locked",
                "--release",
                "--no-default-features",
                "--features",
                "exe,ogg-playback",
            ],
            cwd=folder,
            check=True,
        )
        original = run.exe
        data = {}
        for name, v in inputs():
            assert keyboard(v) == v
            ref = run.run(v)
            try:
                run.exe = folder / "target/release/doukutsu-rs"
                lines = run.run(v).splitlines(True)
            finally:
                run.exe = original
            assert (
                "".join(l for l in lines if not l.startswith(("EXIT ", "REFIRE ")))
                == ref
            )
            a = list(run.rows(ref))
            events = []
            shots = []
            for l in lines:
                if l.startswith("@ "):
                    i = int(l.split()[1])
                if l.startswith("REFIRE ") and 7400 <= i < 8850:
                    shots.append([i, l.strip().split()[1:], a[i][1], a[i + 1][14]])
                if l.startswith("EXIT ") and (
                    name in ("route", "passage 1") or i >= len(a) - 8
                ):
                    events.append([i, l.strip().split()[1:], a[i][:11], a[i + 1][:11]])
            data[name] = {"events": events, "shots": shots, "end": a[-1][:11]}
            print(name, len(events), events[-1][:2] if events else None)
        Path("boostexit.json").write_text(json.dumps(data, indent=1) + "\n")


if __name__ == "__main__":
    main()
