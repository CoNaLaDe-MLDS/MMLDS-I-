# Schema Overview

Ziel ist das JSON-Format `scene` mit `environment`, optionalen `objectGroups` und einer `objects`-Liste.
Objekte besitzen Felder wie `objectId`, `objectType`, `position`, `rotation`, `dimensions`, `group`, `relativePositioning`, `offset`, `children`, `anchors`, `specification`.
`childSceneObject` hat **keine absolute** `position`, sondern nur `relativePositioning`.
