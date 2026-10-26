class_name ScreenFade
extends ColorRect
## Full-screen black rectangle used for scene transitions.
##
## Each screen drops one of these on top of its own CanvasLayer, so a transition
## never needs a global singleton. `play_in()` fades the new scene from black,
## `play_out()` fades to black and emits `faded_out` when it is safe to change
## scene.

signal faded_out

@export var fade_in_time := 0.32
@export var fade_out_time := 0.22

var _tween: Tween


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	visible = false
	play_in()


func play_in(duration: float = -1.0) -> void:
	var time := fade_in_time if duration < 0.0 else duration
	_kill_tween()
	visible = true
	mouse_filter = Control.MOUSE_FILTER_STOP
	modulate.a = 1.0
	if time <= 0.0:
		_finish_in()
		return
	_tween = create_tween()
	_tween.set_pause_mode(Tween.TWEEN_PAUSE_PROCESS)
	_tween.tween_property(self, "modulate:a", 0.0, time) \
		.set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	_tween.tween_callback(_finish_in)


func play_out(duration: float = -1.0) -> void:
	var time := fade_out_time if duration < 0.0 else duration
	_kill_tween()
	visible = true
	mouse_filter = Control.MOUSE_FILTER_STOP
	modulate.a = 0.0
	if time <= 0.0:
		modulate.a = 1.0
		faded_out.emit()
		return
	_tween = create_tween()
	_tween.set_pause_mode(Tween.TWEEN_PAUSE_PROCESS)
	_tween.tween_property(self, "modulate:a", 1.0, time) \
		.set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN)
	_tween.tween_callback(func() -> void: faded_out.emit())


func _finish_in() -> void:
	modulate.a = 0.0
	visible = false
	mouse_filter = Control.MOUSE_FILTER_IGNORE


func _kill_tween() -> void:
	if _tween != null and _tween.is_valid():
		_tween.kill()
	_tween = null
