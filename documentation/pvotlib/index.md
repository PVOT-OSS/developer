---
title: Get started with PvotLib
eyebrow: PvotLib
sidebar: pvotlib
permalink: /documentation/pvotlib/
summary: The design system behind every Pvot app. Compose components, motion and glass, plus a theme for apps still on XML layouts.
---

## The libraries

| Artifact | What it is |
|---|---|
| `com.prauga.pvot:design-system` | Theme, tokens, motion and components for Compose |
| `com.prauga.pvot:core-ui` | `UiState` and the loading, empty and error screens |
| `com.prauga.pvot:design-system-views` | `PvotTheme` for XML layouts and Material Components, no Compose |

They are released together under one version. Min SDK is 24.

## Add the dependency

Add the repository in `settings.gradle.kts`. No account or token is needed.

```kotlin
dependencyResolutionManagement {
    repositories {
        google()
        mavenCentral()
        maven("https://pvot-oss.github.io/PvotLib/maven") {
            content { includeGroup("com.prauga.pvot") }
        }
    }
}
```

Then the libraries, for example through the version catalog:

```toml
[versions]
pvot = "1.2.0"

[libraries]
pvot-design-system = { group = "com.prauga.pvot", name = "design-system", version.ref = "pvot" }
pvot-core-ui = { group = "com.prauga.pvot", name = "core-ui", version.ref = "pvot" }
```

```kotlin
dependencies {
    implementation(libs.pvot.design.system)
    implementation(libs.pvot.core.ui)
}
```

Compose UI, Material 3 and Activity Compose come with them.

Each [release](https://github.com/PVOT-OSS/PvotLib/releases) also has the AARs attached. A bare AAR
doesn't bring its dependencies, so add the Compose BOM, `androidx.compose.ui:ui`, `ui-graphics`,
`material3` and `androidx.activity:activity-compose` yourself. In AOSP the libraries build inline as
`PvotDesignSystem` and `PvotCoreUi`.

## Theme your app

```kotlin
class MainActivity : PvotBaseActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setPvotContent {
            PvotAppTheme {
                // Your app
            }
        }
    }
}
```

`PvotBaseActivity` and `setPvotContent` set up edge-to-edge drawing. Every component reads its colors,
shapes and motion from the theme.

## Next

- [Design and component rules](rules/): which component to use for what, and the tokens.
- [Guide](guide/): every token, motion spec and component.
- [Release notes](release-notes/).
- The catalog app (`catalog/` in the repository) shows every component on a phone.
