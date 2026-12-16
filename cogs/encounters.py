import asyncio

from typing import cast

import discord

from discord.ext import commands

from entities.command_data import ENCOUNTERS_COMMANDS, command_kwargs
from entities.encounter_data import ENCOUNTER_WINDOW, ENCOUNTER_XP_UNIT
from helpers import checks, encounter_utils, gets, utils
from helpers.messages import EncountersMsg
from queries import demon_queries, gem_queries, player_queries, server_level_queries, server_queries
from views.common_view import MessageView
from views.encounter_view import EncounterViewInitial


class Encounters(commands.Cog):
	"""Cog handles standard type demon encounters. Encounter is represented as a layout view with options as buttons."""

	def __init__(self, bot: commands.Bot):
		self.bot = bot

	@checks.in_set_channel()
	@commands.command(**command_kwargs(ENCOUNTERS_COMMANDS, "encounter"))
	async def encounter_demon_command(self, ctx: commands.Context) -> None:
		"""Command to trigger a daily demon encounter."""

		# player_id = gets.get_player_id(ctx)
		user_id, server_id = gets.get_user_server_ids(ctx)
		set_channel = await server_queries.get_dedicated_channel(server_id)
		send_to_channel = cast(discord.TextChannel, self.bot.get_channel(set_channel) if set_channel else ctx.channel)

		# player_id = None if new player.
		player_id = await player_queries.get_player_id(user_id, server_id)

		# If its the player's first encounter, send the tutorial one instead.
		if player_id is None:
			return await self._start_tutorial_encounter(send_to_channel, user_id, server_id, ctx.author.name)

		player_data = await player_queries.get_player(player_id)

		# Check if player has to still wait for the encounter window.
		time_until = utils.get_time_until(player_data.encounter_timer, ENCOUNTER_WINDOW)

		# If encounter has already been made in this period, send a message with how long remaining.
		if time_until is not None:
			await MessageView.send(send_to_channel, EncountersMsg.encounter_cooldown(time_until))
			return

		# If encounter is available, calculate rank of demon then select a random one from it.
		count, server_cap = await asyncio.gather(
			encounter_utils.get_num_available_for_encounters(server_id),
			server_level_queries.get_rank_cap(server_id),
		)
		average_rank = player_data.party_stats.average
		demon = await demon_queries.get_demon_by_distribution(player_id, average_rank, server_cap)

		# Get the current window so we enforce rolls reset on the hour.
		current_window = encounter_utils.get_current_encounter_window()

		# Start the encounter.
		await asyncio.gather(
			player_queries.set_encounter_timer(player_id, current_window),
			EncounterViewInitial.start(send_to_channel, demon, player_data.user_id, count=count),
			gem_queries.increase_gem_meter(player_id, unit=ENCOUNTER_XP_UNIT),
		)

	@checks.is_developer()
	@checks.has_profile()
	@commands.command(**command_kwargs(ENCOUNTERS_COMMANDS, "test_encounter"))
	async def test_encounter_command(self, ctx: commands.Context, *, name: str | None) -> None:
		"""Command to start a test encounter with a random demon. Name can be provided."""
		try:
			player_id = gets.get_player_id(ctx)
			user_id = gets.get_user_id(ctx)

			if name:
				d = await demon_queries.get_demon_by_name(player_id, name)
			else:
				d = await demon_queries.get_random_demon()

			if d is None:
				print(f"WARN: Demon {name} was None.")
				return

			await EncounterViewInitial.start(ctx.channel, d, user_id, count=3)

		except Exception as e:
			raise RuntimeError(f"test_encounter_command | {e}")

	async def _start_tutorial_encounter(
		self,
		send_to_channel: discord.TextChannel,
		user_id: int,
		server_id: int,
		player_name: str,
	) -> None:
		"""Stores new player data into the DB and begins a forced encounter with a Pixie that acts as a tutorial."""

		if await player_queries.setup_player(user_id, server_id):
			await MessageView.send(send_to_channel, EncountersMsg.introduction(player_name))

			tut_demon = "pixie"
			demon = await demon_queries.get_demon_by_name(player_id=-1, demon_name=tut_demon)

			if demon is None:
				raise RuntimeError(f"Demon {tut_demon} was not found in the database.")

			await EncounterViewInitial.start(
				send_to_channel,
				demon,
				user_id,
				count=1,
				user_exclusive_to=user_id,
				tutorial=True,
			)


async def setup(bot: commands.Bot) -> None:
	await bot.add_cog(Encounters(bot))
