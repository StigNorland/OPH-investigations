"""Additional tests after the 17 December baseline. Run with python -m instruments.followup."""

import run


def main():
    run.SUITES.clear()
    run.SUITES.update(
        equilibrium="E101 and E112 restoring force, preparation and evolution sensitivity",
        conventions="E010 E107 hopping signs and E043 response orientation",
        remnants="E219 four resolutions and localized charge diagnostics",
        telegraph="E071 analytic crossing statistics and Floquet stability",
    )
    run.main()


if __name__ == "__main__":
    main()
