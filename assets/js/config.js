/** THEM 1947 - site config */
window.SITE_CONFIG = {
  name: "THEM 1947",
  legalName: "THEM 1947",
  tagline: "Grey-series 3D prints and digital files.",
  domain: "https://them1947.com",
  web3formsAccessKey: "",
  videos: {
    landing: "/assets/video/landing.mp4",
    brief: "/assets/video/classified-brief.mp4",
    litFlight: "/assets/video/litflight.mp4",
    litFlightRedirectBeforeEndSec: 1.5,
    poster: "/assets/brand/landing-dashboard.png",
  },
  links: {
    makerWorld: "https://makerworld.com/en/@user_935464230",
    commercialMembership:
      "https://makerworld.com/en/@user_935464230#commercial-membership-open",
    buyMeACoffee: "https://buymeacoffee.com/brewer177j",
    litPrintzSite: "https://litprintz.com",
    litPrintzCoozie:
      "https://litprintz.com/products/them-1947-alien-coozie-free-stl",
    witnessFiles: "/files/declassified/",
    intelFeed: "https://theassociatedguess.com",
    /** The Associated Guess (TAG) - unlocked via View all logs easter egg */
    tagWebsite: "https://theassociatedguess.com",
  },
  /** Archive home (/) - single hero spotlight. */
  featuredReleaseHome: {
    makerWorldId: 3680691,
    pathSlug: "iu-led-light-sign-256-x-256-build-plate-version",
    poster:
      "/assets/catalog/classified/iu-led-light-sign-256-x-256-build-plate-version/gallery-01.png",
    eyebrow: "New arrival",
    tagline:
      "IU LED light sign for a 256 mm build plate - desk, wall, or workshop badge with THEM 1947 glow.",
    layout: "arrival",
  },
  /** Classified hub (/files/prints/) - newest drops only (capped). */
  featuredReleasesMax: 5,
  featuredReleases: [
    {
      makerWorldId: 3680691,
      pathSlug: "iu-led-light-sign-256-x-256-build-plate-version",
      poster:
        "/assets/catalog/classified/iu-led-light-sign-256-x-256-build-plate-version/gallery-01.png",
      eyebrow: "New arrival",
      tagline:
        "IU LED light sign for a 256 mm build plate - wall, desk, or display-case lighting.",
    },
    {
      makerWorldId: 3664423,
      pathSlug: "santa-s-little-helper-christmas-ornament-alien",
      poster:
        "/assets/catalog/classified/santa-s-little-helper-christmas-ornament-alien/gallery-01.png",
      eyebrow: "Holiday drop",
      tagline: "Santa's Little Helper - Grey alien ornament for the tree or workshop shelf.",
    },
    {
      makerWorldId: 3659699,
      pathSlug: "frosty-and-the-little-grey-christmas-ornament-them",
      poster:
        "/assets/catalog/classified/frosty-and-the-little-grey-christmas-ornament-them/gallery-01.png",
      eyebrow: "Holiday drop",
      tagline: "Frosty and the Little Grey - snowman meets a Grey for seasonal displays.",
    },
    {
      makerWorldId: 3659422,
      pathSlug: "santa-s-little-grey-stocking-them-1947-alien-greys",
      poster:
        "/assets/catalog/classified/santa-s-little-grey-stocking-them-1947-alien-greys/gallery-01.png",
      eyebrow: "Holiday drop",
      tagline: "Santa's Little Grey stocking - hearth, mantle, or collector case accent.",
    },
    {
      makerWorldId: 3646279,
      pathSlug: "them-1947-alien-greys-christmas-ornament-ufo",
      poster:
        "/assets/catalog/classified/them-1947-alien-greys-christmas-ornament-ufo/gallery-01.png",
      eyebrow: "Holiday drop",
      tagline:
        "Christmas UFO ornament - glowing saucer Greys for shelves, workshops, and collectors.",
    },
  ],
  /** Primary spotlight for landing easter eggs (matches featuredReleaseHome). */
  featuredRelease: {
    makerWorldId: 3680691,
    pathSlug: "iu-led-light-sign-256-x-256-build-plate-version",
    poster:
      "/assets/catalog/classified/iu-led-light-sign-256-x-256-build-plate-version/gallery-01.png",
    eyebrow: "New arrival",
    tagline:
      "IU LED light sign for a 256 mm build plate - desk, wall, or workshop badge with THEM 1947 glow.",
    layout: "arrival",
  },
  /** Lit Printz coozie companion - only shown on this case file. */
  litPrintzCollabRelease: {
    makerWorldId: 3200946,
    pathSlug: "one-hit-wonder-them-1947-alien-greys-3-foot-and-10",
  },
  /** Fully redacted Lit Printz coozie case file (purchase link only). */
  featuredCoozie: {
    pathSlug: "them-1947-alien-coozie",
    href: "/files/prints/them-1947-alien-coozie/",
    title: "THEM 1947 Alien Coozie",
    caseFile: "022-R",
    poster: "/assets/catalog/classified/them-1947-alien-coozie/featured-release.png",
    eyebrow: "Redacted file",
    tagline: "Lit Printz collaboration companion. Clearance withheld - purchase link only.",
    gallery: [
      "/assets/catalog/classified/them-1947-alien-coozie/gallery-01.png",
      "/assets/catalog/classified/them-1947-alien-coozie/gallery-02.png",
    ],
    purchaseUrl:
      "https://litprintz.com/products/them-1947-alien-coozie-free-stl",
  },
  adsense: {
    publisherId: "ca-pub-7048606415692002",
    slots: {
      header: "2936560577",
      footer: "4852277474",
      inContent: "7102817128",
    },
  },
  /** One-week promo logo — auto-reverts after temporaryUntil; Jarvis: scripts/revert-temporary-brand-logo.ps1 */
  brand: {
    defaultLogo: "/assets/brand/logo.png",
    temporaryLogo: "/assets/brand/logo-promo-electronic-warfare.png",
    temporaryUntil: "2026-12-03T00:03:00.000Z",
  },
  /** Owner preview gate - set enabled: true to require clearance on inner pages. */
  previewGate: {
    enabled: false,
    passwordHash: "",
    maxFails: 3,
  },
  /** Landing logs / intel feed easter egg (5 view-logs clicks unlocks TAG). */
  landingDevMode: {
    enabled: false,
    intelFeedLocked: true,
    logsClicksRequired: 5,
  },
};
