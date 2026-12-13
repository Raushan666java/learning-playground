class_name ObstacleSpawner
extends Node2D
## Decides what falls, where, and how fast.
##
## Fairness is enforced here, not left to luck:
##   * nothing spawns within `MIN_PLAYER_GAP` of the player's current column,
##   * a two-obstacle wave always leaves a gap wide enough to pass through,
##   * spawns are pooled, so a run allocates nothing after the first few seconds.

signal spawned(obstacle: Obstacle)

const POOL_MAX := 28
const MARGIN := 36.0
const SPAWN_Y := -90.0
const MIN_PLAYER_GAP := 92.0
const MIN_WAVE_GAP := 190.0
const DOUBLE_SPAWN_START := 15.0

@export var obstacle_scene: PackedScene

var _mode := 0
var _elapsed := 0.0
var _timer := 0.0
var _running := false
var _rng := RandomNumberGenerator.new()
var _pool: Array[Obstacle] = []
var _play_width := 720.0
var _despawn_y := 1400.0
var _player: Node2D
var _last_x := -10000.0
var _spawn_count := 0


func _ready() -> void:
	_rng.randomize()


func configure(mode: int, play_width: float, despawn_y: float) -> void:
	_mode = mode
	_play_width = maxf(200.0, play_width)
	_despawn_y = despawn_y


func start() -> void:
	_running = true
	_elapsed = 0.0
	# A short grace period, so the player can see the board before the first drop.
	_timer = 0.55
	_player = get_tree().get_first_node_in_group("player") as Node2D


func stop() -> void:
	_running = false


## Physics off but on screen: used on game over so blocks hang in place.
func freeze_all() -> void:
	_running = false
	for obstacle in _pool:
		if obstacle.active:
			obstacle.set_physics_process(false)


## Parks every obstacle back in the pool. Called on restart.
func reset() -> void:
	_running = false
	_elapsed = 0.0
	_timer = 0.0
	_spawn_count = 0
	_last_x = -10000.0
	for obstacle in _pool:
		obstacle.set_active(false)


func active_count() -> int:
	var total := 0
	for obstacle in _pool:
		if obstacle.active:
			total += 1
	return total


func spawn_count() -> int:
	return _spawn_count


func elapsed() -> float:
	return _elapsed


func _physics_process(delta: float) -> void:
	if not _running:
		return
	_elapsed += delta
	_timer -= delta
	if _timer <= 0.0:
		spawn_wave()
		_timer = GameConfig.spawn_interval_at(_mode, _elapsed)


## Spawns one wave. Public so tests and debugging tools can force a wave.
func spawn_wave() -> void:
	if obstacle_scene == null:
		return
	if _player == null or not is_instance_valid(_player):
		_player = get_tree().get_first_node_in_group("player") as Node2D

	var shapes := _pick_shape_configs()
	var avoid_x := _player.position.x if _player != null else _play_width * 0.5
	var positions := pick_x_positions(
		shapes.size(), _play_width, MARGIN, 70.0, avoid_x,
		MIN_PLAYER_GAP, MIN_WAVE_GAP, _rng)

	var base_speed := GameConfig.speed_at(_mode, _elapsed)
	for i in positions.size():
		var obstacle := _acquire()
		if obstacle == null:
			return
		var config := (shapes[i] as Dictionary).duplicate()
		config["speed"] = base_speed * _rng.randf_range(0.92, 1.08)
		config["despawn_y"] = _despawn_y
		obstacle.activate(Vector2(positions[i], SPAWN_Y), config)
		_last_x = positions[i]
		_spawn_count += 1
		spawned.emit(obstacle)


## How many obstacles this wave, and what they look like.
func _pick_shape_configs() -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	var count := 1
	if _mode != GameConfig.Mode.PRACTICE and _elapsed > DOUBLE_SPAWN_START:
		var chance := minf(0.35, (_elapsed - DOUBLE_SPAWN_START) * 0.02)
		if _rng.randf() < chance:
			count = 2

	for i in count:
		out.append(_random_shape())
	return out


func _random_shape() -> Dictionary:
	var roll := _rng.randi_range(0, 99)
	if roll < 46:
		return {
			"shape": Obstacle.Shape.BLOCK,
			"size": Vector2(68.0, 68.0),
			"spin": 0.0,
			"color": UITheme.MAGENTA,
			"rotation": _rng.randf_range(-0.2, 0.2),
		}
	if roll < 68:
		return {
			"shape": Obstacle.Shape.WHEEL,
			"size": Vector2(76.0, 76.0),
			"spin": _rng.randf_range(1.8, 3.4) * (1.0 if _rng.randf() < 0.5 else -1.0),
			"color": UITheme.AMBER,
		}
	if roll < 87:
		return {
			"shape": Obstacle.Shape.SPIKE,
			"size": Vector2(62.0, 58.0),
			"spin": 0.0,
			"color": UITheme.DANGER,
			"rotation": _rng.randf_range(-0.08, 0.08),
		}
	return {
		"shape": Obstacle.Shape.BAR,
		"size": Vector2(126.0, 34.0),
		"spin": 0.0,
		"color": Color("b06bff"),
		"rotation": 0.0,
	}


func _acquire() -> Obstacle:
	for obstacle in _pool:
		if not obstacle.active:
			return obstacle
	if _pool.size() >= POOL_MAX:
		return null
	var instance := obstacle_scene.instantiate()
	var obstacle := instance as Obstacle
	if obstacle == null:
		push_error("Obstacle scene root is not an Obstacle.")
		instance.free()
		return null
	add_child(obstacle)
	_pool.append(obstacle)
	return obstacle


# ---------------------------------------------------------------- fairness

## Chooses horizontal positions for a wave.
##
## Keeps away from `avoid_x` (the player) and keeps members of the same wave far
## enough apart to fly through. Returns fewer than `count` rather than an unfair
## layout on very narrow screens.
static func pick_x_positions(count: int, play_width: float, margin: float,
		obstacle_width: float, avoid_x: float, min_player_gap: float,
		min_wave_gap: float, rng: RandomNumberGenerator) -> PackedFloat32Array:
	var positions := PackedFloat32Array()
	var low := margin + obstacle_width * 0.5
	var high := play_width - margin - obstacle_width * 0.5

	if high <= low:
		positions.append(play_width * 0.5)
		return positions

	var attempts := 0
	while positions.size() < count and attempts < 120:
		attempts += 1
		var candidate := rng.randf_range(low, high)
		if absf(candidate - avoid_x) < min_player_gap:
			continue
		var too_close := false
		for placed in positions:
			if absf(candidate - placed) < min_wave_gap:
				too_close = true
				break
		if too_close:
			continue
		positions.append(candidate)

	if positions.is_empty():
		# Fallback: push away from the player, then clamp into the field.
		var pushed := avoid_x + (min_player_gap * 1.4 if avoid_x < play_width * 0.5 else -min_player_gap * 1.4)
		positions.append(clampf(pushed, low, high))
	return positions
