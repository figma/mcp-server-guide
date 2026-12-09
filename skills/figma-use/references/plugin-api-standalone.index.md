# Plugin API Index

> Full typings: `plugin-api-standalone.d.ts` (10,771 lines)
> Grep by symbol name to jump to definition. All `L#` line numbers refer to that file.
> This index describes the APIs available through `use_figma`. See the `.d.ts` for full type declarations.

---

## figma.\* — PluginAPI (L4)

### Identity & State

| Member                          | Type                                                                                                                                             |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `apiVersion`                    | `'1.0.0'`                                                                                                                                        |
| `editorType`                    | `'figma' \| 'figjam' \| 'dev' \| 'slides' \| 'buzz'`                                                                                             |
| `fileKey`                       | `string \| undefined`                                                                                                                            |
| `root`                          | `DocumentNode`                                                                                                                                   |
| `currentPage`                   | `PageNode` — **read-only**; sync setter `figma.currentPage = page` does NOT work and throws; use `await figma.setCurrentPageAsync(page)` instead |
| `mixed`                         | `unique symbol` — sentinel for mixed values in selection                                                                                         |
| `skipInvisibleInstanceChildren` | `boolean`                                                                                                                                        |

### Navigation & Lookup

| Method                      | Returns                                                                                   |
| --------------------------- | ----------------------------------------------------------------------------------------- |
| `setCurrentPageAsync(page)` | `Promise<void>` — **MUST use this**; sync setter `figma.currentPage = page` does NOT work |
| `getNodeByIdAsync(id)`      | `Promise<BaseNode \| null>`                                                               |
| `getStyleByIdAsync(id)`     | `Promise<BaseStyle \| null>`                                                              |

### Create Nodes

| Method                              | Returns                                                                                                                                        |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `createFrame()`                     | `FrameNode`                                                                                                                                    |
| `createAutoLayout(direction?)`      | `FrameNode`                                                                                                                                    |
| `createComponent()`                 | `ComponentNode`                                                                                                                                |
| `createComponentFromNode(node)`     | `ComponentNode`                                                                                                                                |
| `createRectangle()`                 | `RectangleNode`                                                                                                                                |
| `createEllipse()`                   | `EllipseNode`                                                                                                                                  |
| `createLine()`                      | `LineNode`                                                                                                                                     |
| `createPolygon()`                   | `PolygonNode`                                                                                                                                  |
| `createStar()`                      | `StarNode`                                                                                                                                     |
| `createVector()`                    | `VectorNode`                                                                                                                                   |
| `createText()`                      | `TextNode`                                                                                                                                     |
| `createSection()`                   | `SectionNode`                                                                                                                                  |
| `createPage()`                      | `PageNode` — Design (`figma.com/design/...`) and FigJam (`figma.com/board/...`); throws in Slides (`figma.com/slides/...`) |
| `createSlice()`                     | `SliceNode`                                                                                                                                    |
| `createTable(rows?, cols?)`         | `TableNode`                                                                                                                                    |
| `createImage(data: Uint8Array)`     | `Image`                                                                                                                                        |
| `createNodeFromSvg(svg)`            | `FrameNode`                                                                                                                                    |
| `importComponentByKeyAsync(key)`    | `Promise<ComponentNode>`                                                                                                                       |
| `importComponentSetByKeyAsync(key)` | `Promise<ComponentSetNode>`                                                                                                                    |
| `importStyleByKeyAsync(key)`        | `Promise<BaseStyle>`                                                                                                                           |

### Styles (Local)

| Method                        | Returns                  |
| ----------------------------- | ------------------------ |
| `createPaintStyle()`          | `PaintStyle`             |
| `createTextStyle()`           | `TextStyle`              |
| `createEffectStyle()`         | `EffectStyle`            |
| `createGridStyle()`           | `GridStyle`              |
| `getLocalPaintStylesAsync()`  | `Promise<PaintStyle[]>`  |
| `getLocalTextStylesAsync()`   | `Promise<TextStyle[]>`   |
| `getLocalEffectStylesAsync()` | `Promise<EffectStyle[]>` |
| `getLocalGridStylesAsync()`   | `Promise<GridStyle[]>`   |
| `createCustomAnimationStyle()` | `CustomAnimationStyle` |
| `getLocalCustomAnimationStylesAsync()` | `Promise<CustomAnimationStyle[]>` |
| `getLocalCustomAnimationStyles()` | `CustomAnimationStyle[]` (deprecated; use async) |
| `moveLocalCustomAnimationStyleAfter(targetNode, reference)` | `void`; reference may be `null` |
| `moveLocalCustomAnimationFolderAfter(targetFolder, reference)` | `void`; reference may be `null` |

### Fonts

| Method                      | Notes                              |
| --------------------------- | ---------------------------------- |
| `loadFontAsync(fontName)`   | **MUST call before any text edit** |
| `listAvailableFontsAsync()` | `Promise<Font[]>`                  |
| `hasMissingFont`            | `boolean`                          |

### Plugin Lifecycle

| Method                  | Notes                                                  |
| ----------------------- | ------------------------------------------------------ |
| `closePlugin(message?)` | Auto-called; use `return` instead to pass results back |

> Undo, notifications, external URLs, version-history saves, and `closePluginWithFailure` are not available through `use_figma`.

### Sub-APIs (properties on figma)

| Property            | Interface        | L#    |
| ------------------- | ---------------- | ----- |
| `figma.variables`   | `VariablesAPI`   | L1141 |
| `figma.motion`      | `MotionAPI`      | L1381 |
| `figma.util`        | `UtilAPI`        | L1419 |
| `figma.viewport`    | `ViewportAPI`    | L1543 |
| `figma.parameters`  | `ParametersAPI`  | L1661 |
| `figma.teamLibrary` | `TeamLibraryAPI` | L1337 |
| `figma.annotations` | `AnnotationsAPI` | L1271 |

> UI, client storage, codegen, payments, text review, timers, Buzz, and constants are not available through `use_figma`.

---

## VariablesAPI — figma.variables (L1141)

```
getVariableByIdAsync(id)                 Promise<Variable | null>    ← preferred; sync deprecated
getVariableCollectionByIdAsync(id)       Promise<VariableCollection | null>    ← preferred; sync deprecated
getLocalVariablesAsync(type?)            Promise<Variable[]>         ← preferred; filter by VariableResolvedDataType; sync deprecated
getLocalVariableCollectionsAsync()       Promise<VariableCollection[]>    ← preferred; sync deprecated
createVariable(name, collection, type)   Variable
createVariableCollection(name)           VariableCollection
createVariableAlias(variable)            VariableAlias
importVariableByKeyAsync(key)            Promise<Variable>
setBoundVariableForPaint(paint, field, variable)    → returns NEW paint — reassign
setBoundVariableForEffect(effect, field, variable)  → returns NEW effect — reassign
setBoundVariableForLayoutGrid(grid, field, variable)
```

**Variable (L9063):** `name`, `resolvedType`, `codeSyntax`, `scopes`, `hiddenFromPublishing`, `valuesByMode`, `variableCollectionId`

- `setVariableCodeSyntax(platform, value)` — platform: `'WEB' | 'ANDROID' | 'iOS'`
- `setValueForMode(modeId, value)`
- `remove()`

**VariableCollection (L9277):** `name`, `modes`, `variableIds`, `defaultModeId`, `hiddenFromPublishing`

- `addMode(name)` → `modeId`; `removeMode(modeId)`; `renameMode(modeId, name)`

---

## Node Types

### Concrete Scene Nodes

| Node                   | L#    | Key characteristics                                |
| ---------------------- | ----- | -------------------------------------------------- |
| `DocumentNode`         | L7875 | Root; `children: PageNode[]`                       |
| `PageNode`             | L8022 | `children`, local styles, `backgrounds`            |
| `FrameNode`            | L8156 | `DefaultFrameMixin` — auto-layout, clips, children |
| `GroupNode`            | L8166 | Children only, no auto-layout                      |
| `ComponentNode`        | L8530 | Like Frame + publishable                           |
| `ComponentSetNode`     | L8513 | Variant set container                              |
| `InstanceNode`         | L8565 | Like Frame; `mainComponent`, `detach()`            |
| `RectangleNode`        | L8223 | `DefaultShapeMixin` + corners                      |
| `EllipseNode`          | L8253 | + `arcData`                                        |
| `LineNode`             | L8242 |                                                    |
| `PolygonNode`          | L8274 |                                                    |
| `StarNode`             | L8295 |                                                    |
| `VectorNode`           | L8322 | Vector paths                                       |
| `TextNode`             | L8340 | Rich text, fonts, segments                         |
| `TextPathNode`         | L8412 | Text along path                                    |
| `BooleanOperationNode` | L8658 | `booleanOperation` property                        |
| `SliceNode`            | L8213 | Export only                                        |
| `SectionNode`          | L9554 | Grouping + fills                                   |
| `TableNode`            | L8719 | `TableCellNode` children                           |

**FigJam only:** `StickyNode` L8679, `ConnectorNode` L8980, `ShapeWithTextNode` L8861, `StampNode` L8705, `CodeBlockNode` L8939, `EmbedNode` L9461, `LinkUnfurlNode` L9501, `MediaNode` L9521

**Slides only:** `SlideNode` L9597, `SlideRowNode` L9627, `SlideGridNode` L9640

**Union types:**

```
type SceneNode  (L9728) = FrameNode | GroupNode | SliceNode | RectangleNode | LineNode
  | EllipseNode | PolygonNode | StarNode | VectorNode | TextNode | ComponentSetNode
  | ComponentNode | InstanceNode | BooleanOperationNode | SectionNode | ...
type BaseNode   (L9724) = DocumentNode | PageNode | SceneNode
```

---

## Mixin Interfaces

| Mixin                        | L#    | Provides                                                                                        |
| ---------------------------- | ----- | ----------------------------------------------------------------------------------------------- |
| `BaseNodeMixin`              | L4033 | `id`, `name`, `type`, `parent`, `remove()`, plugin data                                         |
| `SceneNodeMixin`             | L4181 | `visible`, `locked`, `opacity`, variable bindings                                               |
| `ChildrenMixin`              | L4559 | `children`, `appendChild()`, `insertChild()`, `findAll()`, `findOne()`, `findAllWithCriteria()` |
| `LayoutMixin`                | L4924 | `x`, `y`, `width`, `height`, `rotation`, `resize()`, `rescale()`                                |
| `Transform3dMixin`           | L4983 | `transform3d`, `transformOrigin`                                                                 |
| `Scene3dMixin`               | L4977 | `scene3d` on frame-like containers                                                              |
| `AutoLayoutMixin`            | L5204 | `layoutMode`, axis alignment, padding, `itemSpacing`, `layoutSizingHorizontal/Vertical`         |
| `AutoLayoutChildrenMixin`    | L6024 | `layoutAlign`, `layoutGrow`, sizing — **set AFTER `appendChild()`**                             |
| `GridLayoutMixin`            | L5766 | CSS Grid tracks, gap, template                                                                  |
| `GridChildrenMixin`          | L6087 | grid child positioning                                                                          |
| `GeometryMixin`              | L6446 | `fills`, `strokes`, `strokeWeight`, `strokeAlign`                                               |
| `MinimalFillsMixin`          | L6290 | `fills` only                                                                                    |
| `MinimalStrokesMixin`        | L6208 | `strokes`, `strokeWeight`                                                                       |
| `BlendMixin`                 | L5120 | `opacity`, `blendMode`, `isMask`, `effects`                                                     |
| `CornerMixin`                | L6498 | `cornerRadius`, `cornerSmoothing`                                                               |
| `RectangleCornerMixin`       | L6521 | Per-corner radii                                                                                |
| `ExportMixin`                | L6542 | `exportSettings`, `exportAsync()`                                                               |
| `InteractivityMixin` | L10648 | `getInteractionsAsync()`, `createInteractionAsync()`, `updateActionAsync()` |
| `PublishableMixin`           | L6697 | `description`, `key`, `getPublishStatusAsync()`                                                 |
| `ComponentPropertiesMixin`   | L6998 | `componentProperties`, `addComponentProperty()`                                                 |
| `PluginDataMixin`            | L4124 | `getSharedPluginData()`, `setSharedPluginData()`, `getSharedPluginDataKeys()`                   |
| `FramePrototypingMixin`      | L6638 | `overflowDirection`, `numberOfFixedChildren`                                                    |
| `BaseFrameMixin`             | L6763 | ChildrenMixin + LayoutMixin + AutoLayoutMixin + GeometryMixin + …                               |
| `DefaultFrameMixin`          | L6889 | BaseFrameMixin + FramePrototypingMixin + InteractivityMixin + Transform3dMixin                     |
| `DefaultShapeMixin`          | L6819 | BlendMixin + GeometryMixin + LayoutMixin + Transform3dMixin + ExportMixin + InteractivityMixin     |
| `ExplicitVariableModesMixin` | L7999 | `setExplicitVariableModeForCollection()`                                                        |

---

## 3D Transforms

Feature-detect the 3D Plugin API with `'transform3d' in node` before using it.

| Type / mixin | L# | Provides |
| --- | --- | --- |
| `Transform3d` | L4929 | `NONE`, writable `FIXED_ORDER`, or read-only imported `FREEFORM` transforms |
| `TransformOrigin` | L4961 | X/Y pivot axes in pixels or percent |
| `Scene3d` | L4967 | Scene perspective, preserve-3D, and visibility |
| `Transform3dMixin` | L4983 | `transform3d`, `transformOrigin` |
| `Scene3dMixin` | L4977 | `scene3d` on frame, component, and instance nodes |

`transform3d` uses translateZ → rotateX → rotateY → rotateZ. Perspective belongs on the
container's `scene3d`, not on an individual node.

---

## Paint & Fill (L2741)

| Type            | L#    | Notes                                                                             |
| --------------- | ----- | --------------------------------------------------------------------------------- |
| `SolidPaint`    | L2538 | `type:'SOLID'`, `color: RGB`, `opacity`, `visible`, `blendMode`                   |
| `GradientPaint` | L2593 | `type: 'GRADIENT_LINEAR\|RADIAL\|ANGULAR\|DIAMOND'`, `gradientStops: ColorStop[]` |
| `ImagePaint`    | L2613 | `type:'IMAGE'`, `imageHash`, `scaleMode`                                          |
| `VideoPaint`    | L2649 | `type:'VIDEO'`                                                                    |
| `PatternPaint`  | L2685 | `type:'PATTERN'`                                                                  |
| `type Paint`    | L2741 | Union of all five                                                                 |
| `ColorStop`     | L2507 | `{ position: number, color: RGBA }`                                               |
| `ImageFilters`  | L2526 | exposure, contrast, saturation, etc.                                              |

> **CRITICAL**: Fills/strokes are **read-only arrays** — clone, modify, reassign.

---

## Effects (L2163)

| Type                               | L#    |
| ---------------------------------- | ----- |
| `DropShadowEffect`                 | L2163 |
| `InnerShadowEffect`                | L2206 |
| `BlurEffect` (Normal/Progressive)  | L2298 |
| `NoiseEffect` (Mono/Duo/Multitone) | L2379 |
| `TextureEffect`                    | L2383 |
| `GlassEffect`                      | L2419 |
| `type Effect`                      | L2485 |

---

## Typography

| Type                | L#    | Notes                                                                                  |
| ------------------- | ----- | -------------------------------------------------------------------------------------- |
| `FontName`          | L1850 | `{ family: string, style: string }`                                                    |
| `TextNode`          | L8340 | `characters`, `textAlignHorizontal`, `fontSize`, `fontName`, `getStyledTextSegments()` |
| `StyledTextSegment` | L3255 | Per-range text properties                                                              |
| `LetterSpacing`     | L3195 | `{ value, unit: 'PIXELS'\|'PERCENT' }`                                                 |
| `LineHeight`        | L3199 | `{ value, unit } \| { unit: 'AUTO' }`                                                  |
| `TextCase`          | L1898 | `'ORIGINAL'\|'UPPER'\|'LOWER'\|'TITLE'\|'SMALL_CAPS'`                                  |
| `TextDecoration`    | L1899 | `'NONE'\|'UNDERLINE'\|'STRIKETHROUGH'`                                                 |
| `OpenTypeFeature`   | L1925 | Ligatures, numerals, etc.                                                              |

---

## Variables & Bindings

| Type                          | L#    | Notes                                                                         |
| ----------------------------- | ----- | ----------------------------------------------------------------------------- |
| `Variable`                    | L9063 | Core variable object                                                          |
| `VariableCollection`          | L9277 | Collection of variables + modes                                               |
| `VariableAlias`               | L9031 | Reference to another variable                                                 |
| `VariableValue`               | L9035 | `boolean \| string \| number \| RGB \| RGBA \| MotionEasing \| VariableAlias` |
| `VariableResolvedDataType`    | L9030 | `'BOOLEAN' \| 'COLOR' \| 'FLOAT' \| 'STRING' \| 'TIMING' \| 'EASING'`         |
| `VariableDataType`            | L3396 | Includes `'VARIABLE_ALIAS' \| 'EXPRESSION'`                                   |
| `VariableScope`               | L9036 | Where variable can be applied                                                 |
| `CodeSyntaxPlatform`          | L9062 | `'WEB' \| 'ANDROID' \| 'iOS'`                                                 |
| `VariableBindableNodeField`   | L4497 | Node fields that accept variable binding                                      |
| `VariableBindableTextField`   | L4525 | Text-specific bindable fields                                                 |
| `VariableBindablePaintField`  | L4534 | `'color'`                                                                     |
| `VariableBindableEffectField` | L4537 | `'color'\|'radius'\|'spread'\|'offsetX'\|'offsetY'`                           |

---

## Styles

| Interface        | L#     | Notes                                                  |
| ---------------- | ------ | ------------------------------------------------------ |
| `BaseStyleMixin` | L9789  | `name`, `id`, `key`, `type`, `description`, `remove()` |
| `PaintStyle`     | L9809  | `type:'PAINT'`, `paints: Paint[]`                      |
| `TextStyle`      | L9825  | `type:'TEXT'`, font properties                         |
| `EffectStyle`    | L9898  | `type:'EFFECT'`, `effects: Effect[]`                   |
| `GridStyle`      | L9914  | `type:'GRID'`, `layoutGrids`                           |
| `CustomAnimationStyle` | L9930 | `type:'CUSTOM_ANIMATION'`, `animationEntries`, `addAnimationEntryAsync()`, `removeAnimationEntry()` |
| `type BaseStyle` | L9980 | Union of all five                                      |
| `type StyleType` | L9767  | `'PAINT' \| 'TEXT' \| 'EFFECT' \| 'GRID' \| 'CUSTOM_ANIMATION'`              |

---

## Animation Styles

`AnimationStyleConfiguration` and `AppliedAnimationStyle` distinguish Figma animations (`type: 'FIGMA'`) from custom styles (`type: 'CUSTOM'`). Narrow applied styles by `type` before reading Figma-only properties such as `props`. Custom styles accept `timelineOffset`; entry properties belong to `AnimationEntry`.

| Type | L# |
| ---- | -- |
| `FigmaAnimationStyleConfiguration` | L3639 |
| `CustomAnimationStyleConfiguration` | L3657 |
| `AnimationStyleConfiguration` | L3667 |
| `AppliedFigmaAnimationStyle` | L3672 |
| `AppliedCustomAnimationStyle` | L3684 |
| `AppliedAnimationStyle` | L3691 |
| `AnimationEntry` | L3698 |

---

## Primitives & Geometry

| Type             | L#    | Shape                                         |
| ---------------- | ----- | --------------------------------------------- |
| `Vector`         | L1799 | `{ x: number, y: number }`                    |
| `Rect`           | L1803 | `{ x, y, width, height }`                     |
| `RGB`            | L1812 | `{ r, g, b }` — **0–1 range, not 0–255**      |
| `RGBA`           | L1820 | `{ r, g, b, a }` — **0–1 range**              |
| `Transform`      | L1798 | `[[a,b,tx],[c,d,ty]]` 2×3 affine matrix       |
| `ArcData`        | L2155 | `{ startingAngle, endingAngle, innerRadius }` |
| `Constraints`    | L2500 | `{ horizontal, vertical }: ConstraintType`    |
| `ConstraintType` | L2496 | `'MIN'\|'CENTER'\|'MAX'\|'STRETCH'\|'SCALE'`  |
| `VectorPath`     | L3161 | `{ windingRule, data: string }`               |
| `VectorNetwork`  | L3144 | vertices + segments + regions                 |
| `Guide`          | L2851 | `{ axis, offset }`                            |

---

## Prototyping

Use the Interactivity API for prototype interaction reads and edits in `use_figma`:
`getInteractionsAsync`, `createInteractionAsync`, `updateInteractionAsync`,
`insertActionAsync`, `updateActionAsync`, `replaceActionAsync`, `removeActionAsync`,
`moveActionAsync`, and `removeInteractionAsync`.

The Reactions API is not available in this runtime. Do not read, probe, or write `reactions` or
`setReactionsAsync`, even if another typings file advertises them.

| Type | L# |
| --- | --- |
| `InteractivityMixin` | L10648 |
| `Interaction` | L10176 |
| `SupportedInteractionTrigger` | L10363 |
| `SupportedInteractionAction` | L10396 |
| `InteractionActionPatch` | L10253 |
| `InteractionTransition` | L10418 |
| `Easing` | L3540 |
| `OverflowDirection` | L3958 |
| `OverlayPositionType` | L3962 |

---

## Export

| Type                        | L#    | Notes                                         |
| --------------------------- | ----- | --------------------------------------------- |
| `ExportSettingsImage`       | L2930 | PNG/JPG/WEBP/BMP                              |
| `ExportSettingsSVG`         | L3003 |                                               |
| `ExportSettingsPDF`         | L3022 |                                               |
| `ExportSettingsREST`        | L3036 |                                               |
| `ExportSettingsConstraints` | L2923 | `{ type: 'SCALE'\|'WIDTH'\|'HEIGHT', value }` |

---

## Key Sub-API Surfaces

**ViewportAPI (L1543):** `center: Vector`, `zoom: number`, `scrollAndZoomIntoView(nodes)`, `bounds: Rect`

**UtilAPI (L1419):** `solidPaint(color, overrides?)`, `rgba(color)`, `rgb(color)`, `normalizeMarkdown(markdown)`, `getSfSymbolCharacter(name)`. Color inputs accept CSS strings (including hex), `RGB`, or `RGBA`. Use `solidPaint` for complete solid paints (alpha becomes opacity), `rgb` for RGB fields (alpha is ignored), and `rgba` for gradient-stop/effect colors.

**TeamLibraryAPI (L1337):** `getAvailableLibraryVariableCollectionsAsync()`, `getVariablesInLibraryCollectionAsync(key)`. Import variables with `figma.variables.importVariableByKeyAsync(key)`.

**Image (L9981):** `hash`, `getBytesAsync()`, `getSizeAsync()`

---

## All Symbols (flat — grep these against the .d.ts file)

To find any symbol: `grep -n "^interface Foo\|^type Foo\|^declare type Foo" plugin-api-standalone.d.ts`

```
PluginAPI               VariablesAPI            LibraryVariableCollectionLibraryVariable
AnnotationsAPI          BuzzTextField           BuzzMediaField          TeamLibraryAPI
MotionAPI               UtilAPI                 ViewportAPI             SuggestionResults
ParametersAPI           NodeChangeProperty      Transform               Vector
Rect                    RGB                     RGBA                    FontName
FontVariationSettings   FontNameInput           TextCase                TextDecoration
TextDecorationStyle     FontStyle               TextDecorationOffset    TextDecorationThickness
TextDecorationColor     OpenTypeFeature         ArcData                 DropShadowEffect
InnerShadowEffect       BlurEffectBase          BlurEffectNormal        BlurEffectProgressive
BlurEffect              NoiseEffectBase         NoiseEffectMonotone     NoiseEffectDuotone
NoiseEffectMultitone    NoiseEffect             TextureEffect           GlassEffect
ShaderEffect            Effect                  ConstraintType          Constraints
ColorStop               ImageFilters            SolidPaint              GradientPaint
ImagePaint              VideoPaint              PatternPaint            ShaderPaint
Paint                   ShaderPropertyValue     ShaderPropertyDefinitionShader
Guide                   RowsColsLayoutGrid      GridLayoutGrid          LayoutGrid
ExportSettingsConstraintsExportSettingsImage     ExportSettingsSVGBase   ExportSettingsSVG
ExportSettingsSVGString ExportSettingsPDF       ExportSettingsREST      ExportSettings
WindingRule             VectorVertex            VectorSegment           VectorRegion
VectorNetwork           VectorPath              VectorPaths             LetterSpacing
LineHeight              LeadingTrim             TextWrapStyle           HyperlinkTarget
TextListOptions         BlendMode               MaskType                Font
TextStyleOverrideType   StyledTextSegment       TextPathStartData       Reaction
VariableDataType        ExpressionFunction      Expression              VariableValueWithExpression
VariableData            ConditionalBlock        Action                  SimpleTransition
DirectionalTransition   Transition              Trigger                 Navigation
Easing                  EasingFunctionBezier    EasingFunctionSpring    MotionEasing
PhysicalSpring          NormalizedSpring        AnimationStylePropValue AvailableAnimationStylePropValue
BaseAnimationStyle      AvailableAnimationStyle
FigmaAnimationStyleConfiguration
CustomAnimationStyleConfiguration
AnimationStyleConfiguration
AppliedFigmaAnimationStyle
AppliedCustomAnimationStyle
AppliedAnimationStyle
AnimationEntry
CustomAnimationStyle
KeyframeValue           ManualKeyframeInput     ManualKeyframeTrackInputManualKeyframe
ManualKeyframeBinding   ManualKeyframeTrack     KeyframeBinding         KeyframePropertyFieldName
EffectKeyframeFieldName KeyframeField           ComponentPropKeyframeTracksComponentPropKeyframeBindings
PaintManualKeyframeTrackPaintKeyframeBinding    EffectManualKeyframeTracksEffectKeyframeBindings
ManualKeyframeTracks    Animations              Timeline                OverflowDirection
OverlayPositionType     OverlayBackground       OverlayBackgroundInteractionPublishStatus
ConnectorEndpointPositionConnectorEndpointPositionAndEndpointNodeIdConnectorEndpointEndpointNodeIdAndMagnetConnectorEndpoint
ConnectorStrokeCap      BaseNodeMixin           PluginDataMixin         SceneNodeMixin
MotionNodeMixin         VariableBindableNodeFieldVariableBindableTextFieldVariableBindablePaintField
Transform3d             TransformOriginAxis      TransformOrigin         Scene3d
Transform3dMixin        Scene3dMixin
VariableBindablePaintStyleFieldVariableBindableColorStopFieldVariableBindableEffectFieldVariableBindableEffectStyleField
VariableBindableLayoutGridFieldVariableBindableGridStyleFieldVariableBindableComponentPropertyFieldVariableBindableComponentPropertyDefinitionField
StickableMixin          ChildrenMixin           ConstraintMixin         DimensionAndPositionMixin
LayoutMixin             AspectRatioLockMixin    BlendMixin              ContainerMixin
StrokeCap               StrokeJoin              HandleMirroring         AutoLayoutMixin
GridTrackSize           GridTrackReorderOptions GridTrackReorderEntry   GridLayoutMixin
AutoLayoutChildrenMixin GridChildrenMixin       InferredAutoLayoutResultDetachedInfo
MinimalStrokesMixin     IndividualStrokesMixin  MinimalFillsMixin       VariableWidthPoint
PresetVariableWidthStrokePropertiesCustomVariableWidthStrokePropertiesVariableWidthStrokePropertiesComplexStrokeProperties
ScatterBrushProperties  StretchBrushProperties  BrushStrokeProperties   DynamicStrokeProperties
GeometryMixin           ComplexStrokesMixin     CornerMixin             RectangleCornerMixin
ExportMixin             FramePrototypingMixin   VectorLikeMixin
DocumentationLink       PublishableMixin        DefaultShapeMixin       BaseFrameMixin
DefaultFrameMixin       OpaqueNodeMixin         MinimalBlendMixin       Annotation
AnnotationProperty      AnnotationPropertyType  AnnotationsMixin        Measurement
MeasurementSide         MeasurementOffset       MeasurementsMixin       ComponentPropertiesMixin
BaseNonResizableTextMixinNonResizableTextMixin   NonResizableTextPathMixinTextSublayerNode
DocumentNode            ExplicitVariableModesMixinPageNode                FrameNode
GroupNode               TransformGroupNode      SliceNode               RectangleNode
LineNode                EllipseNode             PolygonNode             StarNode
VectorNode              TextNode                TextPathNode            ComponentPropertyType
InstanceSwapPreferredValueSlotSettings            ComponentPropertyOptionsComponentPropertyDefinitions
ComponentSetNode        ComponentNode           ComponentProperties     InstanceNode
SlotNode                BooleanOperationNode    StickyNode              StampNode
TableNode               TableCellNode           HighlightNode           WashiTapeNode
ShapeWithTextNode       CodeBlockNode           LabelSublayerNode       ConnectorNode
VariableResolvedDataTypeVariableAlias           VariableValue           VariableScope
CodeSyntaxPlatform      Variable                VariableCollection      ExtendedVariableCollection
AnnotationCategoryColor AnnotationCategory      WidgetNode              EmbedData
EmbedNode               LinkUnfurlData          LinkUnfurlNode          MediaData
MediaNode               SectionNode             SlideNode               SlideRowNode
SlideGridNode           InteractiveSlideElementNodeSlideTransition         BaseNode
SceneNode               NodeType                StyleType               InheritedStyleField
StyleConsumers          BaseStyleMixin          PaintStyle              TextStyle
EffectStyle             GridStyle               BaseStyle               Image
FindAllCriteria         TransformModifier       RepeatModifier          LinearRepeatModifier
RadialRepeatModifier    QueryResult             ScreenshotOptions
```

---

## use_figma Conveniences

These helpers are available when running code with `use_figma`.

### Node Methods

| Method / Property                 | Returns / Type  | Description                                |
| --------------------------------- | --------------- | ------------------------------------------ |
| `node.query(selector)`            | `QueryResult`   | CSS-like selector search within subtree    |
| `node.matches(selector)`          | `boolean`       | Test if node matches a selector            |
| `node.set(props)`                 | `this`          | Set multiple properties at once, chainable |
| `await node.screenshot(options?)` | `Promise<void>` | Capture PNG inline in tool response        |
| `node.placeholder`                | `boolean`       | Show/hide shimmer overlay                  |

### figma.io Namespace

| Method                       | Returns | Description                                      |
| ---------------------------- | ------- | ------------------------------------------------ |
| `figma.io.write(path, data)` | `void`  | Write PNG bytes as preview images, separate from the script's return value (at most 5 images, each ≤ 1,000,000 base64 characters) |

### Types

| Type                | Description                                                                                                                         |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| `QueryResult`       | Iterable result from `node.query()` with `.first()`, `.last()`, `.each()`, `.map()`, `.filter()`, `.values()`, `.set()`, `.query()` |
| `ScreenshotOptions` | `{ scale?: number, contentsOnly?: boolean }`                                                                                        |
