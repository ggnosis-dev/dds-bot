from datetime import UTC, datetime, timedelta
from zoneinfo import ZoneInfo

from discord.ext import commands, tasks

from entities.game_data import SYNODIC_MONTH
from helpers.utils import get_moon_phase
from queries import server_queries


class FullMoonEvent(commands.Cog):
	def __init__(self, bot):
		self.bot = bot
		self.check_full_moon.start()

	def within_day_of_full_moon(self, now: datetime) -> bool:
		now_unix = int(now.timestamp())
		days_from_full = abs((get_moon_phase(now_unix) - 0.5) * SYNODIC_MONTH / 86400)
		print(days_from_full)
		return days_from_full <= 3

	def nearest_full_moon(self, now: datetime) -> datetime:
		# 0.5
		phase = get_moon_phase(int(now.timestamp()))

		# (0.5 - 0.5) * 29.53 * 86400 = 0
		# (0.5 - 0.49) * 29.53 * 86400 = 25,513 === 7 hours
		time_to_next = (0.5 - phase) * SYNODIC_MONTH

		# Take time and add it to the current time.
		nearest = now + timedelta(seconds=time_to_next)
		return nearest

	# def is_midnight(self, now: datetime, tz: str):
	# 	local = now.astimezone(ZoneInfo(tz))

	# Task that loops at date of next full moon - 12hrs
	# Turns on task that loops every 15 minutes below.

	@tasks.loop(minutes=15)
	async def check_full_moon(self) -> None:
		"""Run every 15 minutes as timezones are split like that."""

		now = datetime.now(tz=UTC)
		# DEBUG
		# now = now.replace(
		# 	hour=0,
		# 	minute=5,
		# 	second=0,
		# 	microsecond=0,
		# )
		if not self.within_day_of_full_moon(now):
			return

		# nearest = self.nearest_full_moon(now)

		server_times = await server_queries.get_server_times()

		for sid, channel, tz in server_times:
			print(sid, channel, tz)
			# Take now and work out the closest midnight of tz.
			local_time = now.astimezone(ZoneInfo(tz))

			# Add 12 hours or we'll get the current day's midnight which likely would have passed.
			local_midnight = (local_time + timedelta(hours=12)).replace(
				hour=0,
				minute=0,
				second=0,
				microsecond=0,
			)

			# e.g. 11:54 - 12:00 = -6
			since_midnight = local_time - local_midnight

			# Check if it has been midnight with leeway of an hour.
			# 0 <= 86000 < 3600 = False
			# 0 <= 600 < 3600 = True
			if timedelta(0) <= since_midnight < timedelta(hours=1):
				print("PASS MIDNIGHT")


async def setup(bot: commands.Bot) -> None:
	await bot.add_cog(FullMoonEvent(bot))
