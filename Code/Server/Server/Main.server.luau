--!strict
-- The server's only entry script.

local Core = require(game:GetService("ReplicatedStorage").Shared.Simulation.Core)
local Drops = require(script.Parent.Drops)
local AbilityEffects = require(script.Parent.AbilityEffects)
local LagCompensation = require(script.Parent.LagCompensation)
local Match = require(script.Parent.Match)
local PlayerSettings = require(script.Parent.PlayerSettings)
local ShotResolver = require(script.Parent.ShotResolver)
local Spawner = require(script.Parent.Spawner)
local Spotting = require(script.Parent.Spotting)
local TestRange = require(script.Parent.TestRange)

PlayerSettings.Start()
Spawner.Start()
ShotResolver.Start()
AbilityEffects.Start()
Spotting.Start()
-- Order matters: targets move first, then their positions are recorded.
Core.Start({ TestRange, LagCompensation, Drops })
Match.Start()
