from dataclasses import dataclass

from shared_enums import LevelRewardType


@dataclass
class ServerStats:
	server_id: int
	level: int
	current_level_xp: int
	xp_required: int
	rank_cap: int
	total_xp: int


@dataclass
class LevelReward:
	r_type: LevelRewardType
	value: int | str
	desc: str


@dataclass
class LevelUpData:
	old_level: int
	new_level: int
	rewards: list[LevelReward]


LEVEL_REWARDS: dict[int, LevelReward] = {
	# Start at level 1.
	2: LevelReward(LevelRewardType.RANK, 1, "Rank Cap Increased"),
	5: LevelReward(LevelRewardType.SP_FUSION_KEY, "sp_high_pixie", "Special Fusion for Fairy High Pixie Unlocked"),
	10: LevelReward(LevelRewardType.SP_FUSION_KEY, "sp_king_frost", "Special Fusion for Tyrant King Frost Unlocked"),
	# 10: LevelReward(LevelRewardType.KEY, "faction_unlock", "Alignments and Factions Unlocked"),
	75: LevelReward(LevelRewardType.SP_FUSION_KEY, "sp_old_one", "Special Fusion for Foul Old One Unlocked"),
	80: LevelReward(LevelRewardType.SP_FUSION_KEY, "sp_loki", "Special Fusion for Tyrant Loki Unlocked"),
}

TIMEZONE_OPTIONS = {
	"Pacific/Pago_Pago": "Midway Atoll",
	"Pacific/Honolulu": "Hawaii",
	"America/Anchorage": "Alaska",
	"America/Los Angeles": "US Pacific",
	"America/Denver": "US Mountain",
	"America/Chicago": "US Central",
	"America/New_York": "US Eastern",
	"America/Mexico_City": "Mexico/Central America",
	"America/Santiago": "Chile",
	"America/Sao_Paulo": "Brazil",
	"Europe/London": "UK/Ireland",
	"Europe/Paris": "Central Europe",
	"Europe/Athens": "Eastern Europe",
	"Europe/Moscow": "Moscow",
	"Asia/Tehran": "Iran",
	"Asia/Dubai": "Gulf",
	"Asia/Karachi": "Pakistan",
	"Asia/Kolkata": "India",
	"Asia/Dhaka": "Bangladesh",
	"Asia/Bangkok": "Southeast Asia",
	"Asia/Shanghai": "China",
	"Asia/Tokyo": "Japan/Korea",
	"Australia/Sydney": "Australia East",
	"Pacific/Noumea": "New Caledonia",
	"Pacific/Auckland": "New Zealand",
}
