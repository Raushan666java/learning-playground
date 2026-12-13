class_name Monetization
extends RefCounted
## Deliberate stub. There is no ad SDK in this project yet.
##
## The game calls only these functions, so adding AdMob later means filling in
## one file plus an Android plugin - no gameplay or UI rewrite. Everything here
## reports "unavailable" on purpose: no fake ads, no placeholder revenue, and no
## network calls from a game that has not passed consent or policy review.
##
## Integration steps are documented in README.md -> "Monetization".

## Flip to true only after the real SDK, account and consent flow exist.
const ADS_ENABLED := false
## Interstitials are never shown during gameplay and never back to back.
const MIN_RUNS_BETWEEN_INTERSTITIALS := 3


static func ads_available() -> bool:
	return ADS_ENABLED and OS.has_feature("mobile")


## A rewarded revive needs a real, filled ad. Until then the button stays hidden.
static func reward_revive_available() -> bool:
	return false


## Calls `on_finished` with true only when the player actually earned the reward.
static func request_rewarded_revive(on_finished: Callable) -> void:
	# No SDK: report failure rather than pretending an ad played.
	on_finished.call(false)


## Returns true when an interstitial was actually shown. The game-over screen
## may call this between runs; it always declines while ads are disabled.
static func maybe_show_interstitial(_runs_since_last: int) -> bool:
	return false
