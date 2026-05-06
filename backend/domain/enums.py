from enum import Enum

class TaskStatus(str, Enum):
    DONE = 'done'
    IN_WORK = 'in-work'
    IN_WAIT = 'in-wait'