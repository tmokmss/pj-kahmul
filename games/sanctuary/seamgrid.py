import json
import subprocess
import tempfile
from pathlib import Path

from data import root

# physics.rs の test_block_hit と上側の斜面2種類。移動後の位置を入力する。
model = r"""
fn main() {
 let map=include_bytes!("tiles");
 let u=512;
 for side in [-1i32,1] {
  let edge=if side<0 {153} else {154};
  let mut min=100000;
  let mut hits=0;
  let mut count=0;
  for height in 144*u..=176*u {
   for delta in 0..=1535 {
    let mut x=edge*16*u+side*(13*u-delta);
    let mut y=height;
    let col=x/(16*u);
    let row=y/(16*u);
    for (a,b) in [(0,0),(1,0),(0,1),(1,1)] {
     let attr=map[((row+b)*160+col+a) as usize];
     let cx=(col+a)*16*u;
     let cy=(row+b)*16*u;
     match attr {
      0x41=>{
       if (y-cy).abs()<12*u && (x-cx).abs()>5*u && (x-cx).abs()<13*u {
        x=cx+(x-cx).signum()*13*u;
       }
       if (x-cx).abs()<10*u && (y-cy).abs()>8*u && (y-cy).abs()<16*u {
        y=cy+(y-cy).signum()*16*u;
       }
      }
      0x50|0x53=>{
       let bottom=cy+12*u+(if attr==0x50 {-1} else {1})*((x-cx)/2);
       if (x-cx).abs()<8*u && y<bottom && y>cy-16*u {y=bottom;}
      }
      0|0x40=>(),
      _=>panic!("unexpected tile {}",attr)
     }
    }
    min=min.min(side*(x-edge*16*u));
    if side*(x-edge*16*u)<13*u {hits+=1;}
    count+=1;
   }
  }
  println!("{} {} {} {}",side,count,hits,min);
 }
}
"""
if __name__ == "__main__":
    tiles = (root / "Hell.pxa").read_bytes()
    data = (root / "Hell3.pxm").read_bytes()[8:]
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp)
        (p / "tiles").write_bytes(bytes(tiles[i] for i in data))
        (p / "main.rs").write_text(model)
        subprocess.run(
            [Path.home() / ".cargo/bin/rustc", "-O", "main.rs"], cwd=p, check=True
        )
        out = subprocess.check_output(["./main"], cwd=p, text=True)
        print(out)
        results = [
            dict(
                zip(
                    ["side", "cases", "inside", "min_distance"],
                    map(int, line.split()),
                    strict=True,
                )
            )
            for line in out.splitlines()
        ]
        Path("seamgrid.json").write_text(json.dumps(results) + "\n")
