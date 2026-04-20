from typing import Annotated, Literal, TypedDict, Union, get_args

MessageRole = Literal["user", "assistant", "system"]

LLMPos = Literal["a", "b"]
LLM_POS: tuple[LLMPos, ...] = get_args(LLMPos)

TurnChoice = Literal["both_good", "both_bad", "a_better", "b_better", "idk"]
LLM_CHOICE: tuple[TurnChoice, ...] = get_args(TurnChoice)

# Preferences
PositivePref = Literal["useful", "complete", "creative", "clear_formatting"]
POSITIVE_PREFS: tuple[PositivePref, ...] = get_args(PositivePref)
NegativePref = Literal["incorrect", "superficial", "instructions_not_followed"]
NEGATIVE_PREFS: tuple[NegativePref, ...] = get_args(NegativePref)
AllPref = Literal[PositivePref | NegativePref]
ALL_PREFS: tuple[AllPref, ...] = get_args(AllPref)

# LLM selection modes
SelectionMode = Literal["random", "big-vs-small", "small-models", "custom"]
SELECTION_MODES: tuple[SelectionMode, ...] = get_args(SelectionMode)
DEFAULT_SELECTION_MODE: SelectionMode = "random"

# LLM custom selection (tuple of 0, 1, or 2 LLM ids, or None)
CustomLLMSelection = tuple[str, ...] | None

TableName = Literal["conversations", "votes", "reactions"]
TABLE_NAMES: tuple[TableName, ...] = get_args(TableName)

ArchivedReason = Literal[
    "corrupted_no_model",  # some Conversations model_(a|b)_name is None
    "corrupted_against_self",  # some Conversations model_a_name and model_b_name are equal
    "corrupted_no_response",  # some Conversations conversation_(a|b) has no AssistantMessage at all
    "corrupted_response_all_none",  # some Conversations conversation_(a|b) has all its AssistantMessage.content as None
    "corrupted_response_last_none",  # some Conversations conversation_(a|b) has its last AssistantMessage.content as None
    "corrupted_response_some_none",  # some Conversations conversation_(a|b) has at least one AssistantMessage.content as None
    "corrupted_response_all_empty",  # some Conversations conversation_(a|b) has all its AssistantMessage.content as ''
    "corrupted_response_last_empty",  # some Conversations conversation_(a|b) has its last AssistantMessage.content as ''
    "corrupted_response_some_empty",  # some Conversations conversation_(a|b) has at least one AssistantMessage.content as ''
    "corrupted_model_stream",  # some Conversations conversation_(a|b) has at least one AssistantMessage.content with ModelResponse or ModelResponseStream in it
    "corrupted_not_equal_length",  # Conversations conversation_(a&b) lengths are not equal (excluding SystemMessage)
    "corrupted_out_of_range_reactions",
    "corrupted_to_model_msg_reactions",
    "corrupted_no_choice_votes",
    "duplicate",
    "duplicate_has_vote",
    "spam",
    "unknown_llm",
    "unknown",
]
