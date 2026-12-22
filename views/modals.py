import discord

from helpers.messages import UtilityMsgs as Messages
from helpers.utils import get_valid_timezone
from views.common_view import MessageView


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
		# Prioritise input from the more specific input field.
		if self.extra_input.value:
			tz = (self.extra_input.value).replace(" ", "_")

			# Check validity, either assign or respond.
			if get_valid_timezone(tz):
				self.selected_tz = tz
			else:
				await MessageView.reply(
					interaction,
					Messages.invalid_tz(tz),
				)
		# If more specific field had nothing, check select menu.
		elif self.select.values:
			self.selected_tz = self.select.values[0]
		else:
			self.selected_tz = None

		await MessageView.reply(
			interaction,
			Messages.tz_updated(self.selected_tz),
		)
		self.stop()

	def _build_modal(self):

		self.add_item(discord.ui.TextDisplay(content=Messages.tz_select_menu_restriction()))

		options = [
			discord.SelectOption(
				label=name,
				description=iana_key,
				value=iana_key,
				default=True if self.current_tz == iana_key else False,
			)
			for iana_key, name in TIMEZONE_OPTIONS.items()
		]
		self.select = discord.ui.Select(options=options, required=False)
		self.add_item(discord.ui.Label(text="Select A Timezone", component=self.select))

		self.extra_input = discord.ui.TextInput(
			style=discord.TextStyle.short,
			required=False,
			max_length=32,
		)
		self.add_item(discord.ui.Label(text="More Specific Timezone Input", component=self.extra_input))
