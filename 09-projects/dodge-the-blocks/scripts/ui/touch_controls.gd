class_name TouchControls
extends Control
## Two movement pads and a shield button, drawn in code.
##
## Raw touch events are handled here instead of using Control buttons: Buttons
## only track one pointer reliably, while a dodge game needs "hold left AND tap
## shield" at the same time. Each finger is tracked by index, which gives proper
## multi-touch for free. Mouse input mirrors the same behaviour so the desktop
## build can be tested without a phone.

signal direction_changed(direction: float)
signal shield_requested

const PAD_SIZE := Vector2(128.0, 116.0)
const SHIELD_SIZE := 104.0
const SIDE_MARGIN := 28.0
const BOTTOM_MARGIN := 30.0

var _left_rect := Rect2()
var _right_rect := Rect2()
var _shield_rect := Rect2()
var _touches: Dictionary = {}
var _mouse_button := ""
var _last_direction := 0.0
var _runtime_enabled := true
var _shield_ready := true

var _pad_style: StyleBoxFlat
var _pad_pressed_style: StyleBoxFlat
var _shield_style: StyleBoxFlat
var _shield_ready_style: StyleBoxFlat


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	_build_styles()
	_recalc_layout()
	get_viewport().size_changed.connect(_recalc_layout)
	Settings.changed.connect(_on_setting_changed)
	_refresh_visibility()


func _notification(what: int) -> void:
	if what == NOTIFICATION_RESIZED:
		_recalc_layout()


func _build_styles() -> void:
	_pad_style = _style(Color(0.10, 0.14, 0.24, 0.72), Color(0.45, 0.55, 0.80, 0.55), 2)
	_pad_pressed_style = _style(Color(0.16, 0.28, 0.42, 0.92), UITheme.CYAN, 3)
	_shield_style = _style(Color(0.10, 0.14, 0.24, 0.72), Color(0.45, 0.55, 0.80, 0.55), 2)
	_shield_ready_style = _style(Color(0.14, 0.22, 0.30, 0.86), UITheme.AMBER, 3)


func _style(fill: Color, border: Color, width: int) -> StyleBoxFlat:
	var style := StyleBoxFlat.new()
	style.bg_color = fill
	style.border_color = border
	style.set_border_width_all(width)
	style.set_corner_radius_all(26)
	return style


# ---------------------------------------------------------------- layout

func _recalc_layout() -> void:
	if size.x <= 0.0 or size.y <= 0.0:
		return
	var insets := SafeArea.insets(size)
	var bottom := size.y - BOTTOM_MARGIN - float(insets["bottom"])
	var left_margin := SIDE_MARGIN + float(insets["left"])
	var right_margin := SIDE_MARGIN + float(insets["right"])

	_left_rect = Rect2(left_margin, bottom - PAD_SIZE.y, PAD_SIZE.x, PAD_SIZE.y)
	_right_rect = Rect2(size.x - right_margin - PAD_SIZE.x, bottom - PAD_SIZE.y, PAD_SIZE.x, PAD_SIZE.y)
	var shield_x := size.x * 0.5 - SHIELD_SIZE * 0.5
	_shield_rect = Rect2(shield_x, bottom - SHIELD_SIZE, SHIELD_SIZE, SHIELD_SIZE)
	queue_redraw()


## Exposed for tests and for anyone remapping the layout later.
func button_rect(id: String) -> Rect2:
	match id:
		"left":
			return _left_rect
		"right":
			return _right_rect
		"shield":
			return _shield_rect
	return Rect2()


# ---------------------------------------------------------------- enable

func set_enabled(value: bool) -> void:
	_runtime_enabled = value
	_refresh_visibility()


func set_shield_ready(value: bool) -> void:
	if value == _shield_ready:
		return
	_shield_ready = value
	queue_redraw()


func _on_setting_changed(key: String, _value: Variant) -> void:
	if key == "touch_controls":
		_refresh_visibility()


func _refresh_visibility() -> void:
	visible = _runtime_enabled and Settings.touch_controls
	if not visible:
		_release_all()


func _release_all() -> void:
	_touches.clear()
	_mouse_button = ""
	if not is_zero_approx(_last_direction):
		_last_direction = 0.0
		direction_changed.emit(0.0)
	queue_redraw()


# ---------------------------------------------------------------- input

func _input(event: InputEvent) -> void:
	if not visible or not _runtime_enabled:
		return

	if event is InputEventScreenTouch:
		var touch := event as InputEventScreenTouch
		_touch_at(touch.index, _to_local(touch.position), touch.pressed, true)
	elif event is InputEventMouseButton and not OS.has_feature("mobile"):
		var mouse := event as InputEventMouseButton
		if mouse.button_index == MOUSE_BUTTON_LEFT:
			_mouse_at(_to_local(mouse.position), mouse.pressed, true)


func _to_local(point: Vector2) -> Vector2:
	return get_global_transform_with_canvas().affine_inverse() * point


## Shared touch handler. `mark_handled` is false in tests, where there is no
## active input dispatch to consume.
func _touch_at(index: int, point: Vector2, pressed: bool, mark_handled: bool) -> void:
	if pressed:
		if _touches.has(index):
			return
		var id := _hit(point)
		if id.is_empty():
			return
		_touches[index] = id
		if mark_handled:
			get_viewport().set_input_as_handled()
		_after_press(id)
	else:
		if not _touches.has(index):
			return
		var released: String = _touches[index]
		_touches.erase(index)
		if mark_handled:
			get_viewport().set_input_as_handled()
		_after_release(released)


func _mouse_at(point: Vector2, pressed: bool, mark_handled: bool) -> void:
	if pressed:
		if not _mouse_button.is_empty():
			return
		var id := _hit(point)
		if id.is_empty():
			return
		_mouse_button = id
		if mark_handled:
			get_viewport().set_input_as_handled()
		_after_press(id)
	else:
		if _mouse_button.is_empty():
			return
		var released := _mouse_button
		_mouse_button = ""
		if mark_handled:
			get_viewport().set_input_as_handled()
		_after_release(released)


func _hit(point: Vector2) -> String:
	if _shield_rect.has_point(point):
		return "shield"
	if _left_rect.has_point(point):
		return "left"
	if _right_rect.has_point(point):
		return "right"
	return ""


func _after_press(id: String) -> void:
	queue_redraw()
	if id == "shield":
		shield_requested.emit()
	else:
		_emit_direction()


func _after_release(_id: String) -> void:
	queue_redraw()
	_emit_direction()


func _is_down(id: String) -> bool:
	if _mouse_button == id:
		return true
	for value: String in _touches.values():
		if value == id:
			return true
	return false


func _emit_direction() -> void:
	var direction := 0.0
	if _is_down("right"):
		direction += 1.0
	if _is_down("left"):
		direction -= 1.0
	if is_equal_approx(direction, _last_direction):
		return
	_last_direction = direction
	direction_changed.emit(direction)


# ---------------------------------------------------------------- drawing

func _draw() -> void:
	if not visible:
		return

	_draw_pad(_left_rect, _is_down("left"), -1.0)
	_draw_pad(_right_rect, _is_down("right"), 1.0)
	_draw_shield()


func _draw_pad(rect: Rect2, pressed: bool, direction: float) -> void:
	draw_style_box(_pad_pressed_style if pressed else _pad_style, rect)

	var center := rect.position + rect.size * 0.5
	var color := Color(1, 1, 1, 0.92 if pressed else 0.72)
	if direction < 0.0:
		draw_colored_polygon(PackedVector2Array([
			center + Vector2(-22.0, 0.0),
			center + Vector2(14.0, -24.0),
			center + Vector2(14.0, 24.0),
		]), color)
	else:
		draw_colored_polygon(PackedVector2Array([
			center + Vector2(22.0, 0.0),
			center + Vector2(-14.0, -24.0),
			center + Vector2(-14.0, 24.0),
		]), color)


func _draw_shield() -> void:
	var style := _shield_ready_style if _shield_ready else _shield_style
	draw_style_box(style, _shield_rect)

	var center := _shield_rect.position + _shield_rect.size * 0.5
	var fill := UITheme.AMBER if _shield_ready else Color(0.55, 0.60, 0.72, 0.7)
	fill.a = 0.18
	var outline := UITheme.AMBER if _shield_ready else Color(0.55, 0.60, 0.72, 0.8)

	var points := PackedVector2Array([
		center + Vector2(0.0, -26.0),
		center + Vector2(21.0, -15.0),
		center + Vector2(19.0, 6.0),
		center + Vector2(0.0, 25.0),
		center + Vector2(-19.0, 6.0),
		center + Vector2(-21.0, -15.0),
	])
	draw_colored_polygon(points, fill)
	draw_polyline(_closed(points), outline, 3.0)
	if _shield_ready:
		draw_line(center + Vector2(-6.0, 0.0), center + Vector2(0.0, 7.0), UITheme.AMBER, 3.0)
		draw_line(center + Vector2(0.0, 7.0), center + Vector2(10.0, -8.0), UITheme.AMBER, 3.0)


func _closed(points: PackedVector2Array) -> PackedVector2Array:
	var out := PackedVector2Array(points)
	out.append(points[0])
	return out
