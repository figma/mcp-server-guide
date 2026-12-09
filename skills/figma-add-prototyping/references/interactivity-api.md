# Agentic Prototyping Plugin API

Type reference for `use_figma`. This reference contains the MCP-visible
core Prototyping API members and the types needed to call them.

## Types

```ts
interface Vector {
  readonly x: number
  readonly y: number
}

interface RGB {
  readonly r: number
  readonly g: number
  readonly b: number
}

interface RGBA {
  readonly r: number
  readonly g: number
  readonly b: number
  readonly a: number
}

interface VariableAlias {
  type: 'VARIABLE_ALIAS'
  id: string
}

interface EasingFunctionBezier {
  x1: number
  y1: number
  x2: number
  y2: number
}

interface EasingFunctionSpring {
  mass: number
  stiffness: number
  damping: number
  initialVelocity: number
}

interface NormalizedSpring {
  readonly bounce: number
}

interface Easing {
  readonly type:
    | 'EASE_IN'
    | 'EASE_OUT'
    | 'EASE_IN_AND_OUT'
    | 'LINEAR'
    | 'EASE_IN_BACK'
    | 'EASE_OUT_BACK'
    | 'EASE_IN_AND_OUT_BACK'
    | 'CUSTOM_CUBIC_BEZIER'
    | 'GENTLE'
    | 'QUICK'
    | 'BOUNCY'
    | 'SLOW'
    | 'CUSTOM_SPRING'
  readonly easingFunctionCubicBezier?: EasingFunctionBezier
  readonly easingFunctionSpring?: EasingFunctionSpring
}

interface MotionEasing {
  readonly type:
    | 'EASE_IN'
    | 'EASE_OUT'
    | 'EASE_IN_AND_OUT'
    | 'LINEAR'
    | 'EASE_IN_BACK'
    | 'EASE_OUT_BACK'
    | 'EASE_IN_AND_OUT_BACK'
    | 'CUSTOM_CUBIC_BEZIER'
    | 'GENTLE'
    | 'QUICK'
    | 'BOUNCY'
    | 'SLOW'
    | 'CUSTOM_SPRING'
    | 'HOLD'
  readonly easingFunctionCubicBezier?: EasingFunctionBezier
  readonly easingFunctionSpring?: NormalizedSpring
}

interface Interaction {
  readonly id: string
  readonly trigger: InteractionTrigger
  readonly actions: ReadonlyArray<InteractionAction>
}

interface CreateInteractionOptions {
  readonly trigger: SupportedInteractionTrigger
  readonly actions: readonly [SupportedInteractionAction, ...SupportedInteractionAction[]]
}

interface UpdateInteractionOptions {
  readonly interactionId: string
  readonly trigger: SupportedInteractionTrigger
}

interface InsertActionOptions {
  readonly interactionId: string
  readonly index: number
  readonly action: SupportedInteractionAction
}

interface UpdateActionOptions {
  readonly interactionId: string
  readonly index: number
  readonly patch: InteractionActionPatch
}

interface ReplaceActionOptions {
  readonly interactionId: string
  readonly index: number
  readonly action: SupportedInteractionAction
}

interface RemoveActionOptions {
  readonly interactionId: string
  readonly index: number
}

interface MoveActionOptions {
  readonly interactionId: string
  readonly fromIndex: number
  readonly toIndex: number
}

interface RemoveInteractionOptions {
  readonly interactionId: string
}

interface UnsupportedValue {
  readonly type: 'UNSUPPORTED'
}

type InteractionTrigger = SupportedInteractionTrigger | UnsupportedValue

type InteractionTimingValue = number

type InteractionEasingValue = Easing

type SupportedInteractionTrigger =
  | {
      readonly type: 'NONE' | 'ON_CLICK' | 'ON_HOVER' | 'ON_PRESS' | 'ON_DRAG' | 'ON_MEDIA_END'
    }
  | {
      readonly type: 'MOUSE_ENTER' | 'MOUSE_LEAVE' | 'MOUSE_DOWN' | 'MOUSE_UP'
      /** Seconds. */
      readonly delay: number
    }
  | {
      readonly type: 'AFTER_DELAY'
      /** Seconds. */
      readonly delay: InteractionTimingValue
    }
  | {
      readonly type: 'ON_KEY_DOWN'
      readonly device: 'KEYBOARD' | 'XBOX_ONE' | 'PS4' | 'SWITCH_PRO' | 'UNKNOWN_CONTROLLER'
      readonly keyCodes: ReadonlyArray<number>
    }
  | {
      readonly type: 'ON_MEDIA_HIT'
      /** Seconds. */
      readonly mediaHitTime: number
    }

type InteractionAction = SupportedInteractionAction | UnsupportedValue

type SupportedInteractionAction = SupportedInteractionActionNoConditional | ConditionalAction

type SupportedInteractionActionNoConditional =
  | NoneAction
  | NavigateToAction
  | ScrollToAction
  | ChangeToAction
  | OpenOverlayAction
  | SwapOverlayAction
  | GoBackAction
  | CloseOverlayAction
  | OpenUrlAction
  | UpdateMediaRuntimeAction
  | SetVariableAction
  | SetVariableModeAction

type InteractionTransition =
  | {
      readonly type: 'INSTANT'
    }
  | {
      readonly type: 'DISSOLVE' | 'SMART_ANIMATE' | 'SCROLL_ANIMATE'
      readonly easing: InteractionEasingValue
      /** Seconds. */
      readonly duration: InteractionTimingValue
    }
  | {
      readonly type: 'MOVE_IN' | 'MOVE_OUT' | 'PUSH' | 'SLIDE_IN' | 'SLIDE_OUT'
      readonly direction: 'LEFT' | 'RIGHT' | 'TOP' | 'BOTTOM'
      readonly matchLayers: boolean
      readonly easing: InteractionEasingValue
      /** Seconds. */
      readonly duration: InteractionTimingValue
    }

interface NoneAction {
  readonly type: 'NONE'
}

interface InteractionDestinationActionFields {
  /** The destination node ID, or `null` for the "None" destination. */
  readonly destinationId: string | null
  readonly transition: InteractionTransition
  readonly resetScrollPosition?: boolean
  readonly resetVideoPosition?: boolean
  readonly resetInteractiveComponents?: boolean
}

interface NavigateToAction extends InteractionDestinationActionFields {
  readonly type: 'NAVIGATE_TO'
}

interface ScrollToAction extends InteractionDestinationActionFields {
  readonly type: 'SCROLL_TO'
}

interface ChangeToAction extends InteractionDestinationActionFields {
  readonly type: 'CHANGE_TO'
}

interface OpenOverlayAction extends InteractionDestinationActionFields {
  readonly type: 'OPEN_OVERLAY'
  readonly overlayRelativePosition?: Vector
}

interface SwapOverlayAction extends InteractionDestinationActionFields {
  readonly type: 'SWAP_OVERLAY'
}

interface GoBackAction {
  readonly type: 'GO_BACK'
}

interface CloseOverlayAction {
  readonly type: 'CLOSE_OVERLAY'
}

interface OpenUrlAction {
  readonly type: 'OPEN_URL'
  readonly url: string
  readonly openInNewTab?: boolean
}

type UpdateMediaRuntimeAction =
  | {
      readonly type: 'UPDATE_MEDIA_RUNTIME'
      readonly destinationId: string | null
      readonly mediaAction:
        'PLAY' | 'PAUSE' | 'TOGGLE_PLAY_PAUSE' | 'MUTE' | 'UNMUTE' | 'TOGGLE_MUTE_UNMUTE'
    }
  | {
      readonly type: 'UPDATE_MEDIA_RUNTIME'
      readonly destinationId: string | null
      readonly mediaAction: 'SKIP_FORWARD' | 'SKIP_BACKWARD'
      /** Seconds. */
      readonly amountToSkip: number
    }
  | {
      readonly type: 'UPDATE_MEDIA_RUNTIME'
      readonly destinationId: string | null
      readonly mediaAction: 'SKIP_TO'
      /** Seconds. */
      readonly newTimestamp: number
    }

interface SetVariableAction {
  readonly type: 'SET_VARIABLE'
  readonly variableId: string
  readonly variableValue: InteractionVariableData
}

interface SetVariableModeAction {
  readonly type: 'SET_VARIABLE_MODE'
  readonly variableCollectionId: string
  readonly variableModeId: string
}

interface ConditionalAction {
  readonly type: 'CONDITIONAL'
  readonly conditionalBlocks: readonly [
    InteractionConditionalIfBlock,
    InteractionConditionalElseBlock,
  ]
}

interface InteractionConditionalIfBlock {
  readonly condition: InteractionVariableData
  readonly actions: readonly [
    SupportedInteractionActionNoConditional,
    ...SupportedInteractionActionNoConditional[],
  ]
}

interface InteractionConditionalElseBlock {
  readonly actions: readonly [
    SupportedInteractionActionNoConditional,
    ...SupportedInteractionActionNoConditional[],
  ]
}

type InteractionVariableDataType =
  'BOOLEAN' | 'COLOR' | 'EASING' | 'EXPRESSION' | 'FLOAT' | 'STRING' | 'TIMING' | 'VARIABLE_ALIAS'

type InteractionVariableResolvedDataType =
  'BOOLEAN' | 'COLOR' | 'EASING' | 'FLOAT' | 'STRING' | 'TIMING'

interface InteractionVariableAlias {
  readonly type: 'VARIABLE_ALIAS'
  readonly id: string
}

type InteractionExpressionFunction =
  | 'ADDITION'
  | 'SUBTRACTION'
  | 'MULTIPLICATION'
  | 'DIVISION'
  | 'EQUALS'
  | 'NOT_EQUAL'
  | 'LESS_THAN'
  | 'LESS_THAN_OR_EQUAL'
  | 'GREATER_THAN'
  | 'GREATER_THAN_OR_EQUAL'
  | 'AND'
  | 'OR'
  | 'NOT'
  | 'STRINGIFY'
  | 'TERNARY'
  | 'VAR_MODE_LOOKUP'
  | 'NEGATE'
  | 'IS_TRUTHY'

interface InteractionVariableExpression {
  readonly expressionFunction: InteractionExpressionFunction
  readonly expressionArguments: ReadonlyArray<InteractionVariableData>
}

type InteractionVariableValue =
  | boolean
  | string
  | number
  | RGB
  | RGBA
  | MotionEasing
  | InteractionVariableAlias
  | InteractionVariableExpression

interface InteractionVariableData {
  readonly type: InteractionVariableDataType
  readonly resolvedType: InteractionVariableResolvedDataType
  readonly value: InteractionVariableValue
}

type InteractionActionPatch =
  | NavigateToActionPatch
  | ScrollToActionPatch
  | ChangeToActionPatch
  | OpenOverlayActionPatch
  | SwapOverlayActionPatch
  | OpenUrlActionPatch
  | UpdateMediaRuntimeActionPatch
  | SetVariableActionPatch
  | SetVariableModeActionPatch
  | ConditionalActionPatch

interface InteractionDestinationActionPatchFields {
  /** The destination node ID, or `null` to select "None". Omit to keep the current destination. */
  readonly destinationId?: string | null
  readonly transition?: InteractionTransition
  readonly resetScrollPosition?: boolean
  readonly resetVideoPosition?: boolean
  readonly resetInteractiveComponents?: boolean
}

interface NavigateToActionPatch extends InteractionDestinationActionPatchFields {
  readonly actionType: 'NAVIGATE_TO'
}

interface ScrollToActionPatch extends InteractionDestinationActionPatchFields {
  readonly actionType: 'SCROLL_TO'
}

interface ChangeToActionPatch extends InteractionDestinationActionPatchFields {
  readonly actionType: 'CHANGE_TO'
}

interface OpenOverlayActionPatch extends InteractionDestinationActionPatchFields {
  readonly actionType: 'OPEN_OVERLAY'
  readonly overlayRelativePosition?: Vector
}

interface SwapOverlayActionPatch extends InteractionDestinationActionPatchFields {
  readonly actionType: 'SWAP_OVERLAY'
}

interface OpenUrlActionPatch {
  readonly actionType: 'OPEN_URL'
  readonly url?: string
  readonly openInNewTab?: boolean
}

interface UpdateMediaRuntimeActionPatch {
  readonly actionType: 'UPDATE_MEDIA_RUNTIME'
  readonly destinationId?: string | null
  readonly mediaAction?:
    | 'PLAY'
    | 'PAUSE'
    | 'TOGGLE_PLAY_PAUSE'
    | 'MUTE'
    | 'UNMUTE'
    | 'TOGGLE_MUTE_UNMUTE'
    | 'SKIP_FORWARD'
    | 'SKIP_BACKWARD'
    | 'SKIP_TO'
  /** Seconds. */
  readonly amountToSkip?: number
  /** Seconds. */
  readonly newTimestamp?: number
}

interface SetVariableActionPatch {
  readonly actionType: 'SET_VARIABLE'
  readonly variableId?: string
  readonly variableValue?: InteractionVariableData
}

interface SetVariableModeActionPatch {
  readonly actionType: 'SET_VARIABLE_MODE'
  readonly variableCollectionId?: string
  readonly variableModeId?: string
}

interface ConditionalActionPatch {
  readonly actionType: 'CONDITIONAL'
  readonly conditionalBlocks: ConditionalAction['conditionalBlocks']
}

type KeyframePropertyFieldName =
  | 'CORNER_RADIUS'
  | 'STROKE_WEIGHT'
  | 'STACK_SPACING'
  | 'STACK_PADDING_LEFT'
  | 'STACK_PADDING_TOP'
  | 'STACK_PADDING_RIGHT'
  | 'STACK_PADDING_BOTTOM'
  | 'WIDTH'
  | 'HEIGHT'
  | 'RECTANGLE_TOP_LEFT_CORNER_RADIUS'
  | 'RECTANGLE_TOP_RIGHT_CORNER_RADIUS'
  | 'RECTANGLE_BOTTOM_LEFT_CORNER_RADIUS'
  | 'RECTANGLE_BOTTOM_RIGHT_CORNER_RADIUS'
  | 'BORDER_TOP_WEIGHT'
  | 'BORDER_BOTTOM_WEIGHT'
  | 'BORDER_LEFT_WEIGHT'
  | 'BORDER_RIGHT_WEIGHT'
  | 'STACK_COUNTER_SPACING'
  | 'OPACITY'
  | 'GRID_ROW_GAP'
  | 'GRID_COLUMN_GAP'
  | 'TRANSLATION_X'
  | 'TRANSLATION_Y'
  | 'TRANSLATION_XY'
  | 'ROTATION'
  | 'SCALE_X'
  | 'SCALE_Y'
  | 'SCALE_XY'
  | 'PATH_TRIM_START'
  | 'PATH_TRIM_END'

type EffectKeyframeFieldName =
  | 'OFFSET_X'
  | 'OFFSET_Y'
  | 'RADIUS'
  | 'SPREAD'
  | 'COLOR'
  | 'REFRACTION_RADIUS'
  | 'SPECULAR_ANGLE'
  | 'SPECULAR_INTENSITY'
  | 'CHROMATIC_ABERRATION'
  | 'SPLAY'
  | 'REFRACTION_INTENSITY'
  | 'START_RADIUS'
  | 'NOISE_SIZE_X'
  | 'NOISE_SIZE_Y'
  | 'DENSITY'
  | 'EFFECT_OPACITY'
  | 'SECONDARY_COLOR'

type KeyframeField =
  | { readonly type: 'PROPERTY'; readonly name: KeyframePropertyFieldName }
  | {
      readonly type: 'INDEXED_ITEM'
      readonly collection: 'fills' | 'strokes'
      readonly index: number
    }
  | {
      readonly type: 'INDEXED_ITEM'
      readonly collection: 'fills' | 'strokes'
      readonly index: number
      readonly propertyId: string
    }
  | {
      readonly type: 'INDEXED_ITEM'
      readonly collection: 'effects'
      readonly index: number
      readonly field: EffectKeyframeFieldName
    }
  | {
      readonly type: 'INDEXED_ITEM'
      readonly collection: 'effects'
      readonly index: number
      readonly propertyId: string
    }

interface InteractivityMixin {
  getInteractionsAsync(): Promise<ReadonlyArray<Interaction>>
  createInteractionAsync(options: CreateInteractionOptions): Promise<Interaction>
  updateInteractionAsync(options: UpdateInteractionOptions): Promise<Interaction>
  insertActionAsync(options: InsertActionOptions): Promise<void>
  updateActionAsync(options: UpdateActionOptions): Promise<InteractionAction>
  replaceActionAsync(options: ReplaceActionOptions): Promise<InteractionAction>
  removeActionAsync(options: RemoveActionOptions): Promise<void>
  moveActionAsync(options: MoveActionOptions): Promise<void>
  removeInteractionAsync(options: RemoveInteractionOptions): Promise<void>
}

interface DefaultShapeMixin extends InteractivityMixin {}
interface DefaultFrameMixin extends InteractivityMixin {}
interface GroupNode extends InteractivityMixin {}
interface TransformGroupNode extends InteractivityMixin {}
```
