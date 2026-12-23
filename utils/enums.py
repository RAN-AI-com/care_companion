from enum import IntEnum, StrEnum


def choices(enum):
    return [(member.value, member.name) for member in enum]


class ChatStatus(StrEnum):
    active = "active"
    enrolled = "enrolled"
    declined = "declined"
    callback = "callback"
    optedOut = "optedout"


class Recency(StrEnum):
    oneMonth = "onemonth"
    year = "year"


class MessageRole(StrEnum):
    user = "user"
    assistant = "assistant"


class AiErrorCode(StrEnum):
    modelUnavailable = "AI_MODEL_UNAVAILABLE"
    keyRejected = "AI_KEY_REJECTED"
    limitReached = "AI_LIMIT_REACHED"
    conversationNotFound = "AI_CONVERSATION_NOT_FOUND"
    promptMissing = "AI_PROMPT_MISSING"
    emptyReply = "AI_EMPTY_REPLY"
    timeout = "AI_TIMEOUT"


class ActionType(IntEnum):
    Created = 1
    Updated = 2
    Deleted = 3


class HttpStatus(IntEnum):
    ok = 200
    created = 201
    badRequest = 400
    notFound = 404
    internalServerError = 500
    # Not 502: Cloudflare replaces a 502 body, which hides our error_code.
    serviceUnavailable = 503


class ErrorCode(IntEnum):
    success = 200
    badRequest = 400
    notFound = 404
    internalServerError = 500