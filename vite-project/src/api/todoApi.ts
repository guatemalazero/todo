
import axios from "axios";
import type { Task, CreateTaskDTO, UpdateTaskDTO } from "./types";

const api = axios.create({
    baseURL: 'http://localhost:8000/crud'
})

export async function createTask(data: CreateTaskDTO): Promise<string>  {
    const response = await api.post<string>('/create_task', data)

    if (response.status === 500) {
        throw new Error('Internal Server Error')
    }

    return response.data
}

export async function getTasks(): Promise<{ tasks: Task[] }> {
    const response = await api.get<{ tasks: Task[] }>('/tasks')

    if (response.status === 500) {
        throw new Error('Internal Server Error')
    }
    
    return response.data
}

export async function updateTask(id: string, data: UpdateTaskDTO): Promise<void> {
    const response = await api.patch<string>(`/update_task/${id}`, data)

    if (response.status === 500) {
        throw new Error('Internal Server Error')
    }

    return
}

export async function deleteTask(id: string): Promise<void> {
    const response = await api.delete(`/delete_task/${id}`)

    if (response.status === 500) {
        throw new Error('Internal Server Error')
    }

    return
}