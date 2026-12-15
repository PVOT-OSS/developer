---
title: Design and component rules
eyebrow: PvotLib
sidebar: pvotlib
permalink: /documentation/pvotlib/rules/
summary: What a Pvot app looks and feels like, which component to reach for, and the tokens that replace literal values.
---

## The design

- **Look.** Minimal and clean: vivid color, generous space, soft filled surfaces, no heavy outlines
  or shadows. Dark is the primary view; check light too.
- **Motion.** Short, eased and a little springy, never sluggish, never bouncing a layout. Press
  feedback on anything tappable, `pvotReveal` for list entrances, the settle curve for state changes.
- **Interaction.** Touch targets are at least 48dp, and the whole surface of a field or row is the
  target. Haptics on meaningful ticks, drag where drag is natural (nav bar, sliders, sheets), and undo
  instead of a confirmation where an action can be reversed.
- **Icons.** [Tabler Icons](https://tabler.io/icons), outline, 24dp, 2dp stroke, round caps, as vector
  drawables tinted through `LocalContentColor`.

## Use the Pvot component

When PvotLib has a component, use it, not the Material one.

| Need | Use | Never |
|---|---|---|
| Bottom navigation | `PvotNavBar` (`compact` driven by scroll) | `NavigationBar` |
| Slider, range | `PvotSlider`, `PvotRangeSlider` | Material `Slider`, `RangeSlider` |
| Text input, search | `PvotTextField` | `TextField`, `OutlinedTextField` |
| Dialog | `PvotDialog` + `PvotDialogAction` | `AlertDialog` |
| Bottom sheet | `PvotBottomSheet` + `PvotSheetItem` | `ModalBottomSheet` |
| Card / surface | `PvotCard` | `Card` |
| Screen scroll container | `PvotScreen` | bare `LazyColumn` |
| Loading placeholder | `PvotSkeleton`; `PvotLoadingContent` for a whole screen | ad-hoc shimmer |
| Loading, empty, error | `UiState<T>`, `PvotLoadingContent`, `PvotEmptyContent`, `PvotErrorContent` | one-off layouts |
| Time, duration | `PvotClockPicker`, `PvotDurationPicker` | Material time picker |
| Group title | `PvotSectionHeader` | ad-hoc `Text` |
| Button | `PvotButton` (`PvotButtonStyle`) | `Button`, `FilledTonalButton`, `TextButton` |
| Floating action button | `PvotFab` | `FloatingActionButton`, `ExtendedFloatingActionButton` |
| Top bar | `PvotTopBar` + `PvotTopBarAction` (`compact` driven by scroll) | `TopAppBar`, `LargeTopAppBar` |
| List item | `PvotListRow`, `PvotLetterTile` | `ListItem` |
| Swipe actions | `PvotSwipeRow` | `SwipeToDismissBox` |
| Fast scroll through a sectioned list | `PvotFastScroller` | a hand-made scrollbar |
| Switch | `PvotSwitch` | `Switch` |
| Settings row | `PvotSwitchRow`, `PvotPreferenceRow` | `ListItem` + `Switch` |
| Menu | `PvotMenu` + `PvotMenuItem` | `DropdownMenu`, `PopupMenu` |
| Segmented choice | `PvotSegmentedControl` | `SegmentedButton` |
| Tabs over a list | `PvotTabRow` | `TabRow`, `PrimaryTabRow` |
| Icon-only button | `PvotIconButton` | `IconButton`, `FilledIconButton` |
| Grouped rows on a card | `PvotListGroup` | `Card` + `HorizontalDivider` |
| Progress, shares | `PvotLinearProgress`, `PvotProportionBar` | `LinearProgressIndicator` |
| Snackbar | `PvotSnackbarHost` | `SnackbarHost` |

Chips, checkboxes, radio buttons and circular progress have no Pvot version yet. Use the Material 3
component with its default parameters; `PvotAppTheme` already styles it, and a Pvot version can
replace it cleanly later. If a screen needs one, open an issue to add it to the library rather than
restyling it in the app.

## Tokens, not literals

| | Use |
|---|---|
| Color | `MaterialTheme.colorScheme.*`. No hex values in app code; a component's own colors live in its `*Colors` and `*Defaults` |
| Space | `PvotSpacing`: XS 4, S 8, M 12, L 16. Screens pad L, items sit M apart, sections about 28dp |
| Shape | `PvotShapes`: Small 8, Card 16, Selection 20, Pill. Dialogs and sheets use 28dp corners |
| Type | `MaterialTheme.typography`. No raw font sizes outside a component |
| Motion | `PvotMotion` and `PvotDurations` |

## Apps with XML layouts

A View-based app parents its theme on `PvotTheme` from `design-system-views` and keeps its layouts;
Material Components widgets restyle on their own. Screens that are being reworked move to Compose
through a `ComposeView` under `PvotAppTheme`.
