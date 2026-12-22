from datetime import UTC, datetime

from discord.ext import commands, tasks

from entities.game_data import SYNODIC_MONTH
from helpers.utils import get_moon_phase
from queries import server_queries


class FullMoonEvent(commands.Cog):
	def __init__(self, bot):
		print("TEST")
		self.bot = bot
		self.check_full_moon.start()

	def within_day_of_full_moon(self, now: datetime) -> bool:
		now_unix = int(now.timestamp())
		days_from_full = abs((get_moon_phase(now_unix) - 0.5) * SYNODIC_MONTH / 86400)
		print(days_from_full)
		return days_from_full <= 3

	@tasks.loop(seconds=15)
	async def check_full_moon(self) -> None:
		now = datetime.now(tz=UTC)
		if not self.within_day_of_full_moon(now):
			return

		server_times = await server_queries.get_server_times()
		for sid, channel, tz in server_times:
			print(sid, channel, tz)
			# Take now and work out the closest midnight of tz.
			pass


async def setup(bot: commands.Bot) -> None:
	await bot.add_cog(FullMoonEvent(bot))
