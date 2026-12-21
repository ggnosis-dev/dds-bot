import discord

from helpers.messages import UtilityMsgs as Messages


class NotificationsModal(discord.ui.Modal):
	def __init__(
		self,
		settings: dict[str, bool],
	):
		super().__init__(title="Notification Settings", timeout=180)

		self.settings = settings
		self._build_modal()

	async def on_submit(self, interaction: discord.Interaction):
		await interaction.response.defer()
		self.stop()

	def _build_modal(self):
		checkboxes = []

		for key, value in self.settings.items():
			cb = discord.ui.Checkbox(default=value)
			self.add_item(discord.ui.Label(text=Messages.get_notification_label(key), component=cb))
			checkboxes.append(cb)

		self.checkboxes = checkboxes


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


class TimezoneModal(discord.ui.Modal):
	def __init__(
		self,
		current_tz: str | None,
	):
		super().__init__(title="Timezone Settings", timeout=180)

		self.current_tz = current_tz
		self._build_modal()

	async def on_submit(self, interaction: discord.Interaction):
		await interaction.response.defer()
		self.stop()

	async def on_select(self, interaction: discord.Interaction):
		pass

	def _build_modal(self):

		self.add_item(discord.ui.TextDisplay(content=Messages.tz_select_menu_restriction()))

		options = [
			discord.SelectOption(
				label=name,
				description=iana_key,
				value=iana_key,
			)
			for iana_key, name in TIMEZONE_OPTIONS.items()
		]
		self.select = discord.ui.Select(options=options)
		self.add_item(discord.ui.Label(text="Select A Timezone", component=self.select))

		self.extra_input = discord.ui.TextInput(
			style=discord.TextStyle.short,
			required=False,
			max_length=32,
		)
		self.add_item(discord.ui.Label(text="More Specific Timezone Input", component=self.extra_input))
