--!strict
-- Movement values, in studs and studs per second. Run speed comes from the held weapon.

return table.freeze({
	WalkSpeed = 9,
	CrouchSpeed = 6,
	JumpHeight = 4.5,

	-- Shots are fully accurate below this speed.
	AccurateSpeed = 5,
	-- Moving inaccuracy reaches its maximum at this speed.
	FullSpreadSpeed = 16,

	-- Eye height above the center of the HumanoidRootPart.
	StandEye = 1.5,
	CrouchEye = 0.2,
})
