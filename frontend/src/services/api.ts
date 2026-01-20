import axios from 'axios';
import { User, Deal, Task, Comment, ApiResponse } from '../types';

const API_BASE_URL = process.env.REACT_APP_API_BASE_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

// Users API
export const UserService = {
    getUsers: async (): Promise<ApiResponse<User[]>> => {
        const response = await api.get('/users');
        return response.data;
    },
    getUser: async (id: number): Promise<ApiResponse<User>> => {
        const response = await api.get(`/users/${id}`);
        return response.data;
    },
    createUser: async (userData: Omit<User, 'id' | 'created_at' | 'updated_at'>): Promise<ApiResponse<User>> => {
        const response = await api.post('/users', userData);
        return response.data;
    },
    updateUser: async (id: number, userData: Partial<User>): Promise<ApiResponse<User>> => {
        const response = await api.put(`/users/${id}`, userData);
        return response.data;
    },
    deleteUser: async (id: number): Promise<ApiResponse<User>> => {
        const response = await api.delete(`/users/${id}`);
        return response.data;
    },
};

// Deals API
export const DealService = {
    getDeals: async (): Promise<ApiResponse<Deal[]>> => {
        const response = await api.get('/deals');
        return response.data;
    },
    getDeal: async (id: number): Promise<ApiResponse<Deal>> => {
        const response = await api.get(`/deals/${id}`);
        return response.data;
    },
    createDeal: async (dealData: Omit<Deal, 'id' | 'created_at' | 'updated_at'>): Promise<ApiResponse<Deal>> => {
        const response = await api.post('/deals', dealData);
        return response.data;
    },
    updateDeal: async (id: number, dealData: Partial<Deal>): Promise<ApiResponse<Deal>> => {
        const response = await api.put(`/deals/${id}`, dealData);
        return response.data;
    },
    deleteDeal: async (id: number): Promise<ApiResponse<Deal>> => {
        const response = await api.delete(`/deals/${id}`);
        return response.data;
    },
};

// Tasks API
export const TaskService = {
    getTasks: async (): Promise<ApiResponse<Task[]>> => {
        const response = await api.get('/tasks');
        return response.data;
    },
    getTask: async (id: number): Promise<ApiResponse<Task>> => {
        const response = await api.get(`/tasks/${id}`);
        return response.data;
    },
    createTask: async (taskData: Omit<Task, 'id' | 'created_at' | 'updated_at'>): Promise<ApiResponse<Task>> => {
        const response = await api.post('/tasks', taskData);
        return response.data;
    },
    updateTask: async (id: number, taskData: Partial<Task>): Promise<ApiResponse<Task>> => {
        const response = await api.put(`/tasks/${id}`, taskData);
        return response.data;
    },
    deleteTask: async (id: number): Promise<ApiResponse<Task>> => {
        const response = await api.delete(`/tasks/${id}`);
        return response.data;
    },
    startTask: async (id: number): Promise<ApiResponse<Task>> => {
        const response = await api.post(`/tasks/${id}/start`);
        return response.data;
    },
    endTask: async (id: number): Promise<ApiResponse<Task>> => {
        const response = await api.post(`/tasks/${id}/end`);
        return response.data;
    },
    approveTask: async (id: number): Promise<ApiResponse<Task>> => {
        const response = await api.post(`/tasks/${id}/approve`);
        return response.data;
    },
};

// Comments API
export const CommentService = {
    getComments: async (): Promise<ApiResponse<Comment[]>> => {
        const response = await api.get('/comments');
        return response.data;
    },
    getComment: async (id: number): Promise<ApiResponse<Comment>> => {
        const response = await api.get(`/comments/${id}`);
        return response.data;
    },
    createComment: async (commentData: Omit<Comment, 'id' | 'created_at'>): Promise<ApiResponse<Comment>> => {
        const response = await api.post('/comments', commentData);
        return response.data;
    },
    updateComment: async (id: number, commentData: Partial<Comment>): Promise<ApiResponse<Comment>> => {
        const response = await api.put(`/comments/${id}`, commentData);
        return response.data;
    },
    deleteComment: async (id: number): Promise<ApiResponse<Comment>> => {
        const response = await api.delete(`/comments/${id}`);
        return response.data;
    },
    uploadPhoto: async (file: File): Promise<ApiResponse<{ photo_url: string }>> => {
        const formData = new FormData();
        formData.append('file', file);

        const response = await api.post('/comments/upload_photo', formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
        });
        return response.data;
    },
};
