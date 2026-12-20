# yvlabs.github.io

This is a host for an Observable page so we can allow viewport meta tag, which is necessary to get breakpoints for responsive design

## Scripture Fights for Me

The Pages workflow builds `/fight-for-me/` from the private game's main branch.
The tracked demo folder here is an earlier snapshot and is excluded from the
build. Edit the game in its source repository. New public file paths must be
listed in `.github/stage-game.py`. No game code runs during staging.

The scheduled build compares the game asset digest with the live `build.txt`
and skips deployment if they match. A push to this host's main branch or a
manual **Publish Pages** run rebuilds the full site. If validation fails, the
existing site stays online.
