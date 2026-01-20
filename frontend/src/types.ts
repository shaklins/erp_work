export interface User {
    id: number;
    telegram_id: number;
    username: string;
    full_name: string;
    role: 'worker' | 'project_manager' | 'accountant' | 'admin' | 'super_admin';
    is_active: boolean;
    created_at: string;
    updated_at: string;
}

export interface Deal {
    id: number;
    name: string;
    description: string;
    manager_id: number;
    status: string;
    created_at: string;
    updated_at: string;
}

export interface Task {
    id: number;
    name: string;
    description: string;
    deal_id: number;
    worker_id: number;
    planned_date: string;
    start_time: string | null;
    end_time: string | null;
    duration: string | null;
    is_completed: boolean;
    is_approved: boolean;
    created_at: string;
    updated_at: string;
}

export interface Comment {
    id: number;
    content: string;
    author_id: number;
    deal_id: number | null;
    task_id: number | null;
    photo_url: string | null;
    created_at: string;
}

export interface ApiResponse<T> {
    data: T;
    message?: string;
    error?: string;
}
