
export const TASK_STATUS = {
    IN_WAIT: 'in-wait',
    IN_WORK: 'in-work',
    DONE: 'done'
} as const

export type TaskStatus =
    typeof TASK_STATUS[keyof typeof TASK_STATUS]

export type Task = {
    id: string;
    name: string;
    status: TaskStatus
}

export type CreateTaskDTO = {
    name: string;
}
export type UpdateTaskDTO = Partial<Pick<Task, 'name' | 'status'>>