#!/bin/sh
# Uloží úpravy C kódu zo src/ do patches/nethack-sk.patch (spustiť po každej zmene v src/)
set -e
cd "$(dirname "$0")"
U=$(cat patches/UPSTREAM)
{ cat <<T
Slovenský preklad NetHacku: úpravy zdrojového kódu.
Slovak translation of NetHack: source code changes.

NOTICE: every file listed below has been MODIFIED from the original NetHack
sources (https://github.com/NetHack/NetHack, branch i18n-wip, commit
$U).  Modified by the nethack-sk project,
first in December 2026; the date of each later change is in the git history.
This is not an official NetHack release.  NetHack may be freely redistributed.
See LICENSE for details.

T
git -C src diff --stat "$U"
echo
git -C src diff "$U"; } >patches/nethack-sk.patch
