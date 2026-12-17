# Upstream attribution

The provider and extractor files marked with SPDX headers are adapted from
[neoser1984/neowatch](https://github.com/neoser1984/neowatch/tree/13b96229ed698251827568ff914ba3b6830e16c9)
at commit `13b96229ed698251827568ff914ba3b6830e16c9`, licensed under GPL-3.0. Copyright remains with the
original contributors. The complete license is included in LICENSE.

Imported modules: DiziBox, DiziMom, DiziPal, Dizilla, FilmMakinesi, FilmModu,
FullHDFilmizlesene, HDFilmCehennemi, SelcukFlix, SezonlukDizi, WebteIzle,
DiziBal, JetFilmizle, KultFilmler, BelgeselX and DiziKorea.
DiziYou, SetFilmIzle and the common domain registry remain maintained here.

Local adaptations: package namespace, dynamic domain resolution at API entry
points, bookmark URL rewriting, shared document request retries, and reporting
success only when a playback link is actually emitted. Source is published in
this repository alongside distributed .cs3 files. Upstream extractor notices
and contributor credits are retained.

The DiziPal and Dizilla main provider classes were subsequently reimplemented against the currently observed public XHR/RSC formats; their upstream-derived extractor helpers retain the original GPL attribution. Rhino-only fallback execution was replaced by the host WebView path for compatibility with NuvioTV.

Machine-readable pins are in upstreams.json. check-upstreams.yml checks every six hours and reports drift without replacing locally adapted code.

On 2 December 2026, upstream changes through `f1b4c6682fb336159adb6336d3d2fe7836700f9b`
were reviewed against the original pin. The comparison changed only InatBox,
RecTV and NeoTeshis files; none of the imported modules changed. `reviewedCommit`
records that review separately from `pinnedCommit`, which remains the original
source attribution. Future checks compare against the reviewed head and still
report new unreviewed commits without altering the attribution pin.

Since 17 December 2026, new commits produce an Actions warning, JSON report and
job summary rather than a failed run. Network/API failures still fail the check.
The changes through `efd31bdba4aeb730db8abeb0d4a9d86a32cd466a` include Dizilla,
HDFilmCehennemi and SelcukFlix updates; they remain pending adaptation/validation.
`reviewedCommit` has not been advanced and no provider update is claimed here.

BelgeselX and DiziKorea were added on 29 November 2026 with the same pinned upstream commit. Local changes add shared domain resolution, ad filtering, current FirePlayer query-hash handling, and exact BelgeselX episode selection in the standalone Nuvio implementation.
