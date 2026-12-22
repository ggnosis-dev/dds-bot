from dataclasses import dataclass

from entities.demon_data import GREETING_LENGTH

DAILY_COOLDOWN = 43200 * 2
DAILY_XP_UNIT = 20
INPUT_DIVIDER = ";"


@dataclass
class CommandData:
	name: str
	help: str
	usage: str
	aliases: list[str] | None = None
	hidden: bool = False


def command_kwargs(command_type: dict[str, CommandData], key: str):
	data = command_type[key]
	return_data = {
		"name": data.name,
		"help": data.help,
		"usage": data.usage,
		"hidden": data.hidden,
	}

	if data.aliases is not None:
		return_data["aliases"] = data.aliases

	return return_data


COG_DESCRIPTIONS = {
	"Compendium": "Commands for viewing your registered demon collection",
	"Customisation": "Commands to customise the demons you own",
	"Encounters": "Commands for encountering demons",
	"Fusion": "Commands to fuse two or more demons together",
	"Items": "Commands for the player's gems and item collections",
	"Party": "Commands for the demons currently in your party",
	"Profile": "Commands for the player profile and badges",
	"ServerCompendium": "Commands for viewing the server's registered demon collection",
	"Shop": "Commands for using the Rag's Jewelrey Shop",
	"Utility": "Commands for miscellaneous checks and tools",
}

COMPENDIUM_COMMANDS = {
	"entry": CommandData(
		name="entry",
		aliases=["en"],
		help=("-# View the entry for a registered demon."),
		usage=">entry | en {demon_name}",
	),
	"compendium": CommandData(
		name="compendium",
		aliases=["comp", "c"],
		help=(
			"-# View your Demonic Compendium, letting you see every demon you have ever recruited."
			" You can view other player's Compendiums by mentioning them,"
			' and can view hidden columns by typing part of "experience", "gemstone" or "tone".'
		),
		usage=">compendium {opt: @player | experience | gemstone | tone}",
	),
	"summon": CommandData(
		name="summon",
		aliases=["sum"],
		help=(
			"-# Summon a registered demon from your Demonic Compendium to your Party for a fee."
			" Provide the demon's name after the command."
		),
		usage=">summon | sum {demon}",
	),
}

CUSTOMISATION_COMMANDS = {
	"demon_colour": CommandData(
		name="demon_colour",
		aliases=["demon_color", "dc"],
		help=(
			"-# If unlocked, change the embed colour for the specified demon."
			" Colour must be provided as a HEX colour code."
			" If no colour is provided, the demons will return to using its default colour."
		),
		usage=">demon_colour | demon_color | dc {demon}; {opt: hex_code}",
	),
	"set_greeting": CommandData(
		name="set_greeting",
		aliases=["sg"],
		help=(
			"-# If unlocked, set the greeting text for the specified demon."
			" Greeting text **MUST INCLUDE** `[d]` for demon name and `[r]` for race name."
			f" It must be no longer than {GREETING_LENGTH} characters long."
			"\n\n-# Optionally, you can include `[s]` for star level, `[k]` for rank, `[g1]`/`[g2]` for gems."
			" You can capitalise letters like `[D]` to have them appear in all caps."
		),
		usage=">set_greeting | sg {demon}; {opt: text}",
	),
}

ENCOUNTERS_COMMANDS = {
	"encounter": CommandData(
		name="encounter",
		aliases=["e"],
		help=(
			"-# Starts an encounter with a demon."
			"\n-# - Each demon has their own **Personality**, so tailor your response to make them happy."
			"\n-# - A demon won't join your party if the strongest demon in your party is significantly lower in rank to it."
			"\n-# - Demon's can appear in groups (up to 5 at a time), with more appearing as the playerbase grows."
			"\n-# - The demon's rank is determined using a random distribution;"
			" up to the **Server's Maximum Rank Capacity** (see **__Server Compendium__** for more details)"
			" and weighted at your own **Party's Average Rank**."
		),
		usage=">encounter | e",
	),
	"test_encounter": CommandData(
		name="test_encounter",
		aliases=["te"],
		help="-# **Developer Only.** Start a test encounter with a random demon.",
		usage=">test_encounter | te {opt: demon}",
	),
}

FUSION_COMMANDS = {
	"fuse": CommandData(
		name="fuse",
		aliases=["f"],
		help=(
			"-# Fuse two demons together into another demon."
			" Fusing with a demon from the Element race will create a demon that is a"
			" tier up or down in the other demon's race."
			"\n\n-# Supposedly accidents can occur..."
		),
		usage=">fuse | f {demon_1}; {demon_2}",
	),
	"special_fusion": CommandData(
		name="special_fusion",
		aliases=["sp_fuse", "sf"],
		help=(
			"-# Fuse more than two demons as ingredients in a special fusion for unique demons."
			" Certain special fusions can be found and unlocked through leveling up the server."
		),
		usage=">special_fusion | sp_fuse | sf",
	),
}

GEMS_COMMANDS = {
	"gems": CommandData(
		name="gems",
		aliases=["g"],
		help="-# Displays your current Gem Collection.",
		usage=">gems | g",
	)
}

ITEMS_COMMANDS = {
	"inventory": CommandData(
		name="inventory",
		aliases=["inv"],
		help="-# View your inventory of acquired items.",
		usage=">inventory | inv",
	),
	"use": CommandData(
		name="use",
		help="-# Use an item on a demon. You can optionally provide an amount to use at once.",
		usage=">use {item}; {demon}; {opt: amount}",
	),
}

PARTY_COMMANDS = {
	"party": CommandData(
		name="party",
		aliases=["p"],
		help=(
			"-# Displays the player's current Party."
			" You can view other player's Compendiums by mentioning them,"
			' and can view hidden columns by typing part of "experience", "gemstone" or "tone".'
		),
		usage=">party | p {opt: @player experience | gemstone | tone}",
	),
	"increase_party": CommandData(
		name="increase_party",
		aliases=["inp"],
		help=(
			"-# Increase number of slots available in your party."
			" Multiple can be upgraded at once by specifying a number."
			" Each new slot's cost increments by 500 MAG."
		),
		usage=">increase_party | inp {opt: number}",
	),
	"leader": CommandData(
		name="leader",
		aliases=["lead", "le"],
		help=(
			"-# View or set the status of the demon leading your Party."
			" Add a demon's name to set that demon to lead the party."
			" The selected demon will hunt for gemstones while you play the game and use the server."
			"\n\n-# Encounters, dailies, fusions and chatting all contribute to the hunt."
		),
		usage=">leader | lead | le {opt: demon}",
	),
	"release": CommandData(
		name="release",
		aliases=["rel"],
		help=(
			"-# Release a demon from your Party to free up space."
			" This does not remove it from your Compendium and you can resummon them anytime using the `>summon` command."
		),
		usage=">release | rel {demon}",
	),
}

PROFILE_COMMANDS = {
	"badges": CommandData(
		name="badges",
		aliases=["b"],
		help=("-# View the badges you have obtained."),
		usage=">badges | b {opt: @player}",
	)
}

SERVER_COMPENDIUM_COMMANDS = {
	"loan": CommandData(
		name="loan",
		aliases=["ln"],
		help=(
			"-# Loan a demon to the Server's Demonic Compendium."
			"\n-# - The demon's rank will help contribute to the overall **Server Level**'s experience."
			"\n-# - A demon can be retrieved again at anytime using the `>return` command."
			"\n-# - If an existing demon is already in the Server's Compendium,"
			" a prompt to replace it will appear given your demon is stronger than it in personal rank."
		),
		usage=">loan | ln {demon}",
	),
	"return": CommandData(
		name="return",
		aliases=["ret"],
		help=(
			"-# Retrieve a demon that has been loaned to the Server's Demonic Compendium."
			" The demon's initial rank will be subtracted from the overall Server Level's experience."
		),
		usage=">return | ret {demon}",
	),
	"server_compendium": CommandData(
		name="server_compendium",
		aliases=["servcomp", "sc"],
		help=(
			"-# Displays the **Server's Demonic Compendium**, letting you see every demon the server's members have loaned"
			" (see `>loan` command)."
			"\n-# - You can view specific player's loaned demons by mentioning them."
		),
		usage=">server_compendium | servcomp | sc {opt: @player}",
	),
	"server_stats": CommandData(
		name="server_stats",
		aliases=["ss"],
		help=(
			"-# View statistics about the server."
			" This includes its **Server Level**, **Server's Maximum Rank Capacity**, **Server Experience**"
			" and how much is required for the next level."
		),
		usage=">server_stats | ss",
	),
}

SHOP_RAGS_COMMANDS = {
	"rags": CommandData(
		name="rags",
		aliases=["r"],
		help=(
			"-# Trade gemstones with Rag at Rag's Jewelry for valuable items"
			" such as incense which can be used to increase the rank of an owned demon."
		),
		usage=">rags | r",
	),
}

UTILITY_COMMANDS = {
	"daily": CommandData(
		name="daily",
		aliases=["d"],
		help="-# Get some free MAG every day.",
		usage=">daily | d",
	),
	"give_item": CommandData(
		name="give_item",
		aliases=["gi"],
		help="-# **Developer Only**. Give item to self.",
		usage=">give_item | gi {item_name}",
	),
	"give_mag": CommandData(
		name="give_mag",
		aliases=["gm"],
		help="-# **Developer Only**. Give MAG to self.",
		usage=">give_mag | gm {number}",
	),
	"notifications": CommandData(
		name="notifications",
		aliases=["notifs"],
		help="-# Update your notification settings.",
		usage=">notifications | notifs {number}",
	),
	"set_channel": CommandData(
		name="set_channel",
		help="-# **Admin Only.** Set the dedicated channel for encounters and alerts.",
		usage=">set_channel {channel_id}",
	),
	"set_timezone": CommandData(
		name="set_timezone",
		help="-# **Admin Only.** Set the timezone for the server.",
		usage=">set_timezone",
	),
	"stuff": CommandData(
		name="stuff",
		aliases=["st"],
		help="-# Check statistics and timers for the player.",
		usage=">stuff | st",
	),
	"tutorial": CommandData(
		name="tutorial",
		aliases=["tu"],
		help="-# Check tutorial progress and your next steps.",
		usage=">tutorial | tu",
	),
	"update_entry": CommandData(
		name="update_entry",
		help="-# **Developer Only**. Update entry's `desc` and/or `origin` for a demon which appear in the entry browser.",
		usage=">update_entry {name} | {column} | {data} | {opt: column} | {opt: data}",
	),
}
