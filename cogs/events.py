from datetime import UTC, datetime, time, timedelta
from zoneinfo import ZoneInfo

from discord.ext import commands, tasks
from discord.utils import sleep_until

from entities.game_data import SYNODIC_MONTH
from helpers.format_utils import format_date_and_time
from helpers.utils import get_moon_phase
from queries import server_queries

# 24 hours to cover all timezones.
WINDOW = timedelta(days=1)


class FullMoonEvent(commands.Cog):
	def __init__(self, bot):
		self.bot = bot
		self.check_full_moon.start()

	async def cog_unload(self):
		self.check_full_moon.cancel()
		self.check_midnight.cancel()

	def next_full_moon(self, now: datetime) -> datetime:
		"""Get the date and time of the next full moon."""

		phase = get_moon_phase(int(now.timestamp()))

		# (0.5 - 0.5) * 29.53 * 86400 = 0
		# (0.5 - 0.49) * 29.53 * 86400 = 25,513 === 7 hours until full.
		nearest_timestamp: float = (0.5 - phase) * SYNODIC_MONTH

		# Take now and add it to the current time.
		time_to_nearest: datetime = now + timedelta(seconds=nearest_timestamp)

		# Add SYNODIC_MONTH if the full moon has already passed to get the next one.
		if now > time_to_nearest + WINDOW:
			time_to_nearest += timedelta(seconds=SYNODIC_MONTH)

		return time_to_nearest

	def next_full_moon_window(self, now: datetime) -> tuple[datetime, datetime]:
		"""Get the start and end window of the next full moon for the midnight check loop to work with."""

		next_full_moon = self.next_full_moon(now)

		return next_full_moon - WINDOW, next_full_moon + WINDOW

	@tasks.loop()
	async def check_full_moon(self) -> None:
		"""
		Task that sleeps until the next full moon, where it will toggle the check_midnight task.
		Can't put date as time parameter in tasks decorataor as we can only specify datetime.time.
		discord.utils.sleep_until instead can take a date, so we will wait for the period when the full moon starts.
		"""

		start, end = self.next_full_moon_window(datetime.now(UTC))
		print("INFO: Next event will occur on: ", format_date_and_time(start), format_date_and_time(end))

		# Async sleep until start of window.
		await sleep_until(start)
		print("INFO: Midnight Full Moon event beginning: ", format_date_and_time(start))
		self.check_midnight.start()

		# Async sleep until end of window.
		await sleep_until(end)
		print("INFO: Midnight Full Moon event ending: ", format_date_and_time(end))
		self.check_midnight.cancel()

		# On loop, new window will be chosen.

	# Every 15 minutes.
	TIMES = [time(hour=h, minute=m) for h in range(24) for m in (0, 15, 30, 45)]

	@tasks.loop(time=TIMES)
	async def check_midnight(self) -> None:
		"""Run every 15 minutes as timezones are split like that."""

		# Get current time.
		now = datetime.now(UTC)
		# now = now.replace(hour=0, minute=5, second=0, microsecond=0)
		print("INFO: Checking if midnight in timezones.")

		# Contains ID, dedicated channel and timezone info.
		server_time_data = await server_queries.get_server_times()

		for sid, channel, tz in server_time_data:
			# Take now and work out the closest midnight of tz.
			local_time = now.astimezone(ZoneInfo(tz))

			if local_time.hour == 0 and local_time.minute < 15:
				print("PASS MIDNIGHT FOR: ", sid, local_time, channel, tz)


async def setup(bot: commands.Bot) -> None:
	await bot.add_cog(FullMoonEvent(bot))
