class_name Player
extends Area2D
## The thing you keep alive.
##
## Movement is velocity based with acceleration, so taps feel smooth instead of
## teleporting. Horizontal clamping uses `bounds`, which the game scene keeps in
## sync with the actual viewport - that is what makes the controls correct on
## every aspect ratio.

signal hit_taken
signal shield_activated
signal shield_ended
signal shield_blocked
signal shield_state_changed(active: bool, cooldown_left: float)

@export var move_speed := 620.0
@export var acceleration := 5200.0
@export var half_width := 26.0
@export var half_height := 30.0
@export var shield_duration := 2.5
@export var trail_points := 7

var shield_cooldown := 11.0

var _velocity_x := 0.0
var _touch_dir := 0.0
var _bounds := Rect2(0.0, 0.0, 720.0, 1280.0)
var _shield_time := 0.0
var _cooldown := 0.0
var _cooldown_report := 0.0
var _alive := true
var _flash := 0.0
var _time := 0.0
var _trail: Array[Vector2] = []
var _body_style: StyleBoxFlat
var _flash_style: StyleBoxFlat


func _ready() -> void:
	add_to_group("player")
	collision_layer = 1
	collision_mask = 2
	monitoring = true
	_body_style = _make_style(UITheme.CYAN, 18)
	_flash_style = _make_style(Color.WHITE, 18)
	var viewport_size := get_viewport_rect().size
	if viewport_size.x > 0.0 and viewport_size.y > 0.0:
		_bounds = Rect2(Vector2.ZERO, viewport_size)
	area_entered.connect(_on_area_entered)


func _make_style(color: Color, radius: int) -> StyleBoxFlat:
	var style := StyleBoxFlat.new()
	style.bg_color = color
	style.set_corner_radius_all(radius)
	style.border_color = Color(1, 1, 1, 0.35)
	style.set_border_width_all(2)
	return style


# ---------------------------------------------------------------- setup

## Playable rectangle in world coordinates. Called by the game scene on resize.
func set_bounds(rect: Rect2) -> void:
	_bounds = rect
	clamp_to_bounds()


func set_shield_cooldown(value: float) -> void:
	shield_cooldown = maxf(1.0, value)


func clamp_to_bounds() -> void:
	var min_x := _bounds.position.x + half_width
	var max_x := _bounds.end.x - half_width
	if max_x < min_x:
		position.x = _bounds.position.x + _bounds.size.x * 0.5
	else:
		position.x = clampf(position.x, min_x, max_x)


# ---------------------------------------------------------------- input

## -1 left, 0 idle, 1 right. Driven by the on-screen touch buttons.
func set_touch_direction(direction: float) -> void:
	_touch_dir = clampf(direction, -1.0, 1.0)


func try_activate_shield() -> bool:
	if not _alive or _shield_time > 0.0 or _cooldown > 0.0:
		return false
	_shield_time = shield_duration
	_cooldown = shield_cooldown
	_cooldown_report = 0.0
	shield_activated.emit()
	shield_state_changed.emit(true, _cooldown)
	queue_redraw()
	return true


func is_shield_active() -> bool:
	return _shield_time > 0.0


func cooldown_left() -> float:
	return _cooldown


func is_alive() -> bool:
	return _alive


# ---------------------------------------------------------------- loop

func _physics_process(delta: float) -> void:
	_time += delta
	if not _alive:
		queue_redraw()
		return

	var cooldown_before := _cooldown
	_cooldown = maxf(0.0, _cooldown - delta)
	if _shield_time > 0.0:
		_shield_time = maxf(0.0, _shield_time - delta)
		if _shield_time <= 0.0:
			shield_ended.emit()
			shield_state_changed.emit(false, _cooldown)

	# Report at a low rate so the HUD can count the cooldown down without a
	# signal on every single physics tick.
	if cooldown_before > 0.0 and _cooldown <= 0.0:
		shield_state_changed.emit(false, 0.0)
	elif _shield_time <= 0.0 and _cooldown > 0.0:
		_cooldown_report += delta
		if _cooldown_report >= 0.1:
			_cooldown_report = 0.0
			shield_state_changed.emit(false, _cooldown)

	var direction := Input.get_axis("move_left", "move_right")
	if absf(_touch_dir) > 0.01:
		direction = _touch_dir
	direction = clampf(direction, -1.0, 1.0)

	_velocity_x = move_toward(_velocity_x, direction * move_speed, acceleration * delta)
	position.x += _velocity_x * delta

	var before := position.x
	clamp_to_bounds()
	if not is_equal_approx(before, position.x):
		_velocity_x = 0.0

	_flash = maxf(0.0, _flash - delta)

	_trail.push_front(position)
	while _trail.size() > trail_points:
		_trail.pop_back()

	if _shield_time > 0.0:
		shield_state_changed.emit(true, _cooldown)

	queue_redraw()


# ---------------------------------------------------------------- collisions

func _on_area_entered(area: Area2D) -> void:
	if not _alive:
		return
	if not (area is Obstacle):
		return
	var obstacle := area as Obstacle
	if not obstacle.active:
		return

	if _shield_time > 0.0:
		_shield_time = 0.0
		shield_blocked.emit()
		shield_state_changed.emit(false, _cooldown)
		obstacle.shatter()
		queue_redraw()
		return

	_alive = false
	_flash = 0.5
	_velocity_x = 0.0
	hit_taken.emit()
	queue_redraw()


## Used by the game scene when a run ends for another reason (objective failed).
func freeze() -> void:
	_alive = false
	_velocity_x = 0.0
	queue_redraw()


# ---------------------------------------------------------------- drawing

func _draw() -> void:
	var tint := UITheme.CYAN
	if _flash > 0.0:
		var t := clampf(_flash / 0.5, 0.0, 1.0)
		tint = UITheme.CYAN.lerp(Color.WHITE, t)

	# Motion trail: older samples are more transparent and smaller.
	for i in range(_trail.size() - 1, -1, -1):
		var sample := _trail[i]
		var age := float(i) / float(maxi(1, trail_points))
		var local := sample - position
		var radius := half_width * (1.0 - age * 0.55)
		draw_circle(local, radius, Color(tint.r, tint.g, tint.b, 0.10 * (1.0 - age)))

	# Soft glow under the body.
	draw_circle(Vector2.ZERO, half_width + 14.0, Color(tint.r, tint.g, tint.b, 0.10))
	draw_circle(Vector2.ZERO, half_width + 6.0, Color(tint.r, tint.g, tint.b, 0.12))

	# Body.
	var rect := Rect2(-half_width, -half_height, half_width * 2.0, half_height * 2.0)
	if _flash > 0.3:
		draw_style_box(_flash_style, rect)
	else:
		draw_style_box(_body_style, rect)
		# Glossy top half.
		draw_rect(Rect2(-half_width + 6.0, -half_height + 6.0, half_width * 2.0 - 12.0, half_height * 0.7),
			Color(1, 1, 1, 0.12))

	# Eyes: they look slightly toward the direction of travel.
	var look := clampf(_velocity_x / maxf(1.0, move_speed), -1.0, 1.0) * 3.0
	var eye_y := -half_height + 20.0
	for side in [-1.0, 1.0]:
		draw_circle(Vector2(side * 10.0 + look, eye_y), 5.0, Color("0b1020"))
		draw_circle(Vector2(side * 10.0 + look + 1.5, eye_y - 1.5), 1.8, Color(1, 1, 1, 0.8))

	# Mouth changes with shield state.
	if _shield_time > 0.0:
		draw_arc(Vector2(0, eye_y + 12.0), 7.0, 0.0, PI, 12, Color("0b1020"), 2.5)
	else:
		draw_line(Vector2(-6, eye_y + 14.0), Vector2(6, eye_y + 14.0), Color("0b1020"), 2.5)

	# Shield bubble with a pulse and a countdown arc.
	if _shield_time > 0.0:
		var pulse := 0.5 + 0.5 * sin(_time * 9.0)
		var radius := half_width + 18.0 + pulse * 3.0
		draw_arc(Vector2.ZERO, radius, 0.0, TAU, 48,
			Color(UITheme.CYAN.r, UITheme.CYAN.g, UITheme.CYAN.b, 0.65), 3.0)
		draw_circle(Vector2.ZERO, radius, Color(UITheme.CYAN.r, UITheme.CYAN.g, UITheme.CYAN.b, 0.06))
