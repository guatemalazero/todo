import { useEffect, useState } from 'react'
import './TasksInterface.css'
import { createTask, updateTask, getTasks, deleteTask } from '../../api/todoApi'
import type { Task, TaskStatus } from '../../api/types'


export function TaskInterface() {


    const [tasks, setTasks] = useState<Task[]>([])
    useEffect(() => {
        const fetchTasks = async (): Promise<void> => {
            const response = await getTasks()
            setTasks(response.tasks)
        }

        fetchTasks()
    }, [])

    const [drafts, setNewDraft] = useState<Record<string, string>>({})
    const [newTaskName, setNewTaskName] = useState<string>('')

    const taskStatusMapping = (status: string): { style: string, text: string } => {
        switch (status) {
            case 'in-work':
                return { style: 'status status-progress', text: 'В процессе' }
            case 'in-wait':
                return { style: 'status status-pending', text: 'Ожидает' }
            case 'done':
                return { style: 'status status-done', text: 'Готово' }
            default:
                return { style: 'status status-pending', text: 'Ожидает' }
        }
    }

    const taskStatusSwitching = (status: string): TaskStatus => {
        switch (status) {
            case 'in-work':
                return 'done'
            case 'in-wait':
                return 'in-work'
            default:
                return 'done'
        }
    }

    return (
        <section className="container tasks-section">
            <div className="page-header">
                <span className="eyebrow">Todo manager</span>
                <h1>Мои задачи</h1>
                <p>
                    Создавай, редактируй, сохраняй и удаляй задачи прямо на одной
                    странице.
                </p>
            </div>

            <form className="create-task-card" onSubmit={

                async (e) => {
                    e.preventDefault()

                    if (newTaskName === '') {
                        return
                    }

                    const newTaskId = await createTask({ name: newTaskName })
                    
                    setTasks((prev) => [...prev, { id: newTaskId, name: newTaskName, status: 'in-wait' }])
                }
            }>
                <div className="form-group">
                    <label htmlFor="task-title">Новая задача</label>
                    <input
                        id="task-title"
                        onChange={
                            (e) => (setNewTaskName(e.target.value))
                        }
                        type="text"
                        placeholder="Например: подключить backend API"
                    />
                </div>

                <button className="create-btn" type="submit">Создать</button>
            </form>

            <div className="tasks-list">
                {
                    tasks.map((task) => {
                        const taskStatusData = taskStatusMapping(task.status)


                        return (
                            <article className="task-card" key={task.id}>
                                <div className="task-info">
                                    <input className="editable-title" value={drafts[task.id] ?? task.name} onChange={
                                        (event) => setNewDraft({ ...drafts, [task.id]: event.target.value })
                                    } />
                                    <span className={taskStatusData.style}>{taskStatusData.text}</span>
                                </div>

                                <div className="task-actions">
                                    <button className="save-btn" onClick={
                                        async () => {
                                            const newName = drafts[task.id]

                                            if (newName == undefined || newName.trim() === '' || newName === task.name) {
                                                return
                                            }
                                                
                                            await updateTask(task.id, { name: drafts[task.id] })

                                            setTasks(tasks.map((t) => {

                                                if (t.id === task.id) {
                                                    return { ...t, name: drafts[task.id] }
                                                } else {
                                                    return t
                                                }
                                            }))

                                        }
                                    }>Сохранить</button>
                                    {
                                        task.status !== 'done' &&
                                        <button className="change-status-btn" onClick={async () => {
                                            await updateTask(task.id, { status: taskStatusSwitching(task.status) })

                                            setTasks(tasks.map((t) => {

                                                if (t.id === task.id) {
                                                    return { ...t, status: taskStatusSwitching(task.status) }
                                                } else {
                                                    return t
                                                }
                                            }))
                                        }


                                        }>Сменить статус</button>
                                    }
                                    <button className="delete-btn" onClick={async () => {
                                        await deleteTask(task.id)
                                        setTasks(tasks.filter((t) => t.id !== task.id))
                                    }}>Удалить</button>
                                </div>
                            </article>
                        )
                    })
                }
            </div>
        </section>
    )
}