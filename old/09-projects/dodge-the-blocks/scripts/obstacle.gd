class_name Obstacle
extends Area2D
## One falling hazard, reused forever via the spawner's pool.
##
## An obstacle is never freed during a run: it is deactivated, parked off screen
## and handed back out. That keeps allocation out of the frame loop.

signal escaped(obstacle: Obstacle)
signal near_miss(points: int)
signal shattered(obstacle: Obstacle, at: Vector2, color: Color)

enum Shape { BLOCK, WHEEL, SPIKE, BAR }

var shape_kind: int = Shape.BLOCK
var size := Vector2(68.0, 68.0)
var fall_speed := 300.0
var spin_speed := 0.0
var tint := UITheme.MAGENTA
var active := false
var despawn_y := 1400.0

var _collision: CollisionShape2D
var _rect_shape: RectangleShape2D
var _circle_shape: CircleShape2D
var _style: StyleBoxFlat
var _player: Node2D
var _awarded_miss := false


func _ready() -> void:
	collision_layer = 2
	collision_mask = 1
	monitoring = true
	_rect_shape = RectangleShape2D.new()
	_circle_shape = CircleShape2D.new()
	_collision = get_node_or_null("CollisionShape2D") as CollisionShape2D
	if _collision == null:
		_collision = CollisionShape2D.new()
		add_child(_collision)
	_collision.shape = _rect_shape
	_style = StyleBoxFlat.new()
	_style.set_corner_radius_all(12)
	_style.border_color = Color(1, 1, 1, 0.28)
	_style.set_border_width_all(2)
	set_active(false)


# ---------------------------------------------------------------- lifecycle

## Configure and launch. Positions are in world space.
func activate(at: Vector2, config: Dictionary) -> void:
	position = at
	shape_kind = int(config.get("shape", Shape.BLOCK))
	size = config.get("size", Vector2(68.0, 68.0)) as Vector2
	fall_speed = float(config.get("speed", 300.0))
	spin_speed = float(config.get("spin", 0.0))
	rotation = float(config.get("rotation", 0.0))
	tint = config.get("color", UITheme.MAGENTA) as Color
	despawn_y = float(config.get("despawn_y", 1400.0))
	_awarded_miss = false
	_player = get_tree().get_first_node_in_group("player") as Node2D
	_style.bg_color = tint
	_apply_collision()
	set_active(true)


func set_active(value: bool) -> void:
	active = value
	visible = value
	monitoring = value
	set_physics_process(value)
	if not value:
		position = Vector2(-1000.0, -1000.0)
	queue_redraw()


func _apply_collision() -> void:
	if _collision == null:
		return
	if shape_kind == Shape.WHEEL:
		_circle_shape.radius = minf(size.x, size.y) * 0.46
		_collision.shape = _circle_shape
	else:
		var shrink := 0.86 if shape_kind == Shape.SPIKE else 0.94
		_rect_shape.size = size * shrink
		_collision.shape = _rect_shape


func _physics_process(delta: float) -> void:
	if not active:
		return
	var previous_y := position.y
	position.y += fall_speed * delta
	if not is_zero_approx(spin_speed):
		rotation += spin_speed * delta

	_check_near_miss(previous_y)

	if position.y - size.y * 0.5 > despawn_y:
		escaped.emit(self)
		set_active(false)


## A pass counts as a near miss when the obstacle crosses the player's row
## inside the collision window plus a small margin. If it were any closer the
## physics engine would already have reported a hit.
func _check_near_miss(previous_y: float) -> void:
	if _awarded_miss or _player == null or not is_instance_valid(_player):
		return
	var player_y := _player.position.y
	if not (previous_y < player_y and position.y >= player_y):
		return
	var dx := absf(position.x - _player.position.x)
	var touching := size.x * 0.5 + 26.0
	if dx < touching + GameConfig.NEAR_MISS_WINDOW:
		_awarded_miss = true
		near_miss.emit(GameConfig.NEAR_MISS_BONUS)


func shatter() -> void:
	if not active:
		return
	shattered.emit(self, position, tint)
	set_active(false)


# ---------------------------------------------------------------- drawing

func _draw() -> void:
	match shape_kind:
		Shape.WHEEL:
			_draw_wheel()
		Shape.SPIKE:
			_draw_spike()
		Shape.BAR:
			draw_style_box(_style, Rect2(-size.x * 0.5, -size.y * 0.5, size.x, size.y))
			draw_line(Vector2(-size.x * 0.5 + 10.0, 0.0), Vector2(size.x * 0.5 - 10.0, 0.0),
				Color(1, 1, 1, 0.25), 3.0)
		_:
			draw_style_box(_style, Rect2(-size.x * 0.5, -size.y * 0.5, size.x, size.y))
			# Inner notch gives the block a bit of depth.
			draw_rect(Rect2(-size.x * 0.22, -size.y * 0.22, size.x * 0.44, size.y * 0.44),
				Color(0, 0, 0, 0.22))


func _draw_wheel() -> void:
	var radius := minf(size.x, size.y) * 0.5
	draw_circle(Vector2.ZERO, radius, tint)
	draw_circle(Vector2.ZERO, radius * 0.58, Color(0.05, 0.07, 0.13, 0.85))
	for i in 4:
		var angle := TAU * float(i) / 4.0
		var dir := Vector2(cos(angle), sin(angle))
		draw_line(dir * radius * 0.55, dir * radius * 0.92, tint, 6.0)
	draw_circle(Vector2.ZERO, radius * 0.18, tint)


func _draw_spike() -> void:
	var half := size.x * 0.5
	var top := -size.y * 0.5
	var bottom := size.y * 0.5
	var points := PackedVector2Array([
		Vector2(-half, bottom),
		Vector2(0.0, top),
		Vector2(half, bottom),
	])
	draw_colored_polygon(points, tint)
	draw_polyline(PackedVector2Array([points[0], points[1], points[2]]),
		Color(1, 1, 1, 0.35), 2.0)
	draw_line(Vector2(0.0, top + size.y * 0.25), Vector2(0.0, bottom - size.y * 0.15),
		Color(1, 1, 1, 0.18), 2.0)
