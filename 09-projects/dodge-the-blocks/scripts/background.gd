class_name Background
extends Node2D
## Layered parallax backdrop: a vertical gradient, drifting stars and a glow at
## the horizon. Drawn procedurally so there are no image assets to ship.

const STAR_COUNT := 64
const BAND_COUNT := 44

var _size := Vector2(720.0, 1280.0)
var _positions: PackedVector2Array = PackedVector2Array()
var _speeds := PackedFloat32Array()
var _radii := PackedFloat32Array()
var _time := 0.0
var _rng := RandomNumberGenerator.new()


func _ready() -> void:
	_rng.seed = 20260210
	_resize()
	get_viewport().size_changed.connect(_resize)


func _resize() -> void:
	var viewport_size := get_viewport_rect().size
	if viewport_size.x <= 0.0 or viewport_size.y <= 0.0:
		return
	_size = viewport_size
	_build_stars()
	queue_redraw()


func _build_stars() -> void:
	_positions.resize(STAR_COUNT)
	_speeds.resize(STAR_COUNT)
	_radii.resize(STAR_COUNT)
	for i in STAR_COUNT:
		_positions[i] = Vector2(_rng.randf_range(0.0, _size.x), _rng.randf_range(0.0, _size.y))
		_speeds[i] = _rng.randf_range(8.0, 46.0)
		_radii[i] = _rng.randf_range(1.0, 2.6)


func _process(delta: float) -> void:
	_time += delta
	for i in _positions.size():
		var point := _positions[i]
		point.y += _speeds[i] * delta
		if point.y > _size.y + 4.0:
			point.y = -4.0
			point.x = _rng.randf_range(0.0, _size.x)
		_positions[i] = point
	queue_redraw()


func _draw() -> void:
	# Gradient, drawn as flat bands. Cheap and avoids needing a texture.
	for band in BAND_COUNT:
		var t := float(band) / float(BAND_COUNT - 1)
		var color := UITheme.BG_TOP.lerp(UITheme.BG_BOTTOM, t)
		var y := _size.y * float(band) / float(BAND_COUNT)
		draw_rect(Rect2(0.0, y, _size.x, _size.y / float(BAND_COUNT) + 1.0), color)

	# Two soft glows: cyan low on the left, magenta high on the right.
	draw_circle(Vector2(_size.x * 0.24, _size.y * 0.94), _size.x * 0.55,
		Color(UITheme.CYAN.r, UITheme.CYAN.g, UITheme.CYAN.b, 0.05))
	draw_circle(Vector2(_size.x * 0.82, _size.y * 0.16), _size.x * 0.48,
		Color(UITheme.MAGENTA.r, UITheme.MAGENTA.g, UITheme.MAGENTA.b, 0.05))

	# Stars, twinkling slightly out of phase with each other.
	for i in _positions.size():
		var twinkle := 0.55 + 0.45 * sin(_time * 1.7 + float(i))
		var alpha := 0.18 + 0.35 * twinkle
		draw_circle(_positions[i], _radii[i], Color(0.85, 0.90, 1.0, alpha))

	# Horizon line at the bottom of the play field.
	var horizon_y := _size.y * 0.995
	draw_rect(Rect2(0.0, horizon_y - 2.0, _size.x, 2.0), Color(UITheme.CYAN.r, UITheme.CYAN.g, UITheme.CYAN.b, 0.18))
