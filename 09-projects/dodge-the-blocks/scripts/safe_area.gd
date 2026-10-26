class_name SafeArea
extends RefCounted
## Converts the Android display safe area into the game's canvas units.
##
## The project uses `canvas_items` stretch with the `expand` aspect, so one
## canvas unit is not one device pixel. The safe-area rectangle comes back in
## screen pixels, which is why everything is scaled by the ratio between the
## canvas and the physical screen before it is used as a margin.

const ZERO := {"top": 0.0, "bottom": 0.0, "left": 0.0, "right": 0.0}


static func insets(viewport_size: Vector2) -> Dictionary:
	var result := ZERO.duplicate()

	if not OS.has_feature("mobile"):
		return result

	var screen := Vector2(DisplayServer.screen_get_size())
	if screen.x <= 0.0 or screen.y <= 0.0:
		return result

	var safe := DisplayServer.get_display_safe_area()
	if safe.size.x <= 0 or safe.size.y <= 0:
		return result

	var scale := minf(viewport_size.x / screen.x, viewport_size.y / screen.y)
	result["top"] = maxf(0.0, float(safe.position.y) * scale)
	result["left"] = maxf(0.0, float(safe.position.x) * scale)
	result["right"] = maxf(0.0, (screen.x - float(safe.position.x + safe.size.x)) * scale)
	result["bottom"] = maxf(0.0, (screen.y - float(safe.position.y + safe.size.y)) * scale)
	return result
