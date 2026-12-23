extends Node

var inputs = []
var held = []
var tick = 0
var log_file = File.new()

func _ready():
	pause_mode = Node.PAUSE_MODE_PROCESS
	var source = File.new()
	source.open(OS.get_environment("ROUTE"), File.READ)
	for block in parse_json(source.get_as_text()):
		for i in range(block.ticks):
			inputs.append(block.held)
	log_file.open(OS.get_environment("TRACE"), File.WRITE)

func _physics_process(_delta):
	if tick == inputs.size():
		log_file.close()
		get_tree().quit()
		return
	var next = inputs[tick]
	for action in ["move_left","move_right","jump","dash","punch","interact"]:
		if next.has(action) != held.has(action):
			var event = InputMap.get_action_list(action)[0].duplicate()
			event.pressed = next.has(action)
			Input.parse_input_event(event)
	held = next
	tick += 1
	call_deferred("observe")

func observe():
	var scene = get_tree().current_scene
	var row = {"tick":tick,"scene":scene.name if scene else "", "paused":get_tree().paused, "level":GameState.current_level, "keys":GameState.keys_collected,"powers":GameState.powerups_unlocked,"letters":GameState.letters_read,"deaths":GameState.player_deaths,"end":GameState.end_time_msec>0}
	if scene and "player" in scene:
		var p = scene.player
		row["active"] = scene.active
		row["xy"] = var2str(p.position)
		row["angle"] = rad2deg(p.position.angle())
		row["alt"] = p.position.length()-p.planet.radius
		row["state"] = p.state
		row["extra"] = p.extra_jumps
		row["ready"] = p.can_dash
		row["grace"] = p.coyote_amount
		row["vertical"] = p.falling_speed
		row["bits"] = Marshalls.raw_to_base64(var2bytes(p.position))
	log_file.store_line(to_json(row))
