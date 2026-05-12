import { apiUrl } from "./api";
import { getUserToken } from "./auth";

export interface WorkflowData {
    id?: string;
    name: string;
    description?: string;
    blocks: any[];
    transform?: { x: number; y: number; scale: number };
    liked?: boolean;
    showTour?: boolean;
}

export interface PaginationResponse {
    data: WorkflowData[];
    pagination: {
        page: number;
        limit: number;
        total: number;
        totalPages: number;
        hasNextPage: boolean;
        hasPrevPage: boolean;
    }
}

export async function saveWorkflow(workflow: WorkflowData): Promise<WorkflowData> {
    const token = getUserToken();
    if (!token) {
        throw new Error('Not authenticated');
    }

    if (!workflow.name || workflow.name.trim().length === 0) {
        throw new Error('Workflow name is required');
    }

    const url = workflow.id
        ? apiUrl(`/api/workflows/${workflow.id}`)
        : apiUrl(`/api/workflows`);

    const method = workflow.id ? 'PUT' : 'POST';

    const body = {
        name: workflow.name.trim(),
        description: workflow.description || null,
        blocks: workflow.blocks || [],
        transform: workflow.transform || null,
        liked: workflow.liked,
        showTour: workflow.showTour,
    };

    try {
        const response = await fetch(url, {
            method,
            headers: {
                'Content-Type': 'application/json',
                Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify(body),
        });

        if (!response.ok) {
            const errorText = await response.text();
            let errorMessage = 'Failed to save workflow';
            try {
                const errorData = JSON.parse(errorText);
                errorMessage = errorData.error || errorMessage;
            } catch {
                errorMessage = errorText || errorMessage;
            }
            throw new Error(`${errorMessage} (Status: ${response.status})`);
        }

        return await response.json();
    } catch (error: any) {
        if (error.message.includes('Failed to fetch')) {
            throw new Error('Сервер не доступен. Проверьте подключение к интернету.');
        }
        throw error;
    }
}

export async function getWorkflows(
    page: number = 1,
    limit: number = 15,
): Promise<PaginationResponse> {
    const token = getUserToken();
    if (!token) {
        throw new Error('Not authenticated');
    }

    try {
        const response = await fetch(apiUrl(`/api/workflows?page=${page}&limit=${limit}`), {
            headers: {
                Authorization: `Bearer ${token}`,
            },
        });

        if (!response.ok) {
            const errorText = await response.text();
            let errorMessage = 'Failed to fetch workflows';
            try {
                const errorData = JSON.parse(errorText);
                errorMessage = errorData.error || errorMessage;
            } catch {
                errorMessage = errorText || errorMessage;
            }
            throw new Error(`${errorMessage} (Status: ${response.status})`);
        }

        return await response.json();
    } catch (error: any) {
        if (error.message.includes('Failed to fetch')) {
            throw new Error('Сервер не доступен. Проверьте подключение к интернету.');
        }
        throw error;
    }
}

export async function deleteWorkflow(id: string): Promise<void> {
    const token = getUserToken();
    if (!token) {
        throw new Error('Not authenticated');
    }

    if (!id || typeof id !== 'string') {
        throw new Error('Workflow ID is required');
    }

    try {
        const response = await fetch(apiUrl(`/api/workflows/${id}`), {
            method: 'DELETE',
            headers: {
                Authorization: `Bearer ${token}`,
            },
        });

        if (!response.ok) {
            const errorText = await response.text();
            let errorMessage = 'Failed to delete workflow';
            try {
                const errorData = JSON.parse(errorText);
                errorMessage = errorData.error || errorMessage;
            } catch {
                errorMessage = errorText || errorMessage;
            }
            throw new Error(`${errorMessage} (Status: ${response.status})`);
        }
    } catch (error: any) {
        if (error.message.includes('Failed to fetch')) {
            throw new Error('Сервер не доступен. Проверьте подключение к интернету.');
        }
        throw error;
    }
}

export async function getWorkflow(id: string): Promise<WorkflowData> {
    const token = getUserToken();
    if (!token) {
        throw new Error('Not authenticated');
    }

    if (!id || typeof id !== 'string') {
        throw new Error('Workflow ID is required');
    }

    try {
        const response = await fetch(apiUrl(`/api/workflows/${id}`), {
            headers: {
                Authorization: `Bearer ${token}`,
            },
        });

        if (!response.ok) {
            const errorText = await response.text();
            let errorMessage = 'Failed to fetch workflow';
            try {
                const errorData = JSON.parse(errorText);
                errorMessage = errorData.error || errorMessage;
            } catch {
                errorMessage = errorText || errorMessage;
            }
            throw new Error(`${errorMessage} (Status: ${response.status})`);
        }

        return await response.json();
    } catch (error: any) {
        if (error.message.includes('Failed to fetch')) {
            throw new Error('Сервер не доступен. Проверьте подключение к интернету.');
        }
        throw error;
    }
}

export async function patchWorkflowShowTour(id: string, showTour: boolean): Promise<void> {
    const token = getUserToken();
    if (!token) throw new Error('Not authenticated');
    if (!id) throw new Error('Workflow ID is required');

    try {
        const response = await fetch(apiUrl(`/api/workflows/${id}`), {
            method: 'PATCH',
            headers: {
                'Content-Type': 'application/json',
                Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify({ showTour }),
        });
        if (!response.ok) {
            const text = await response.text();
            throw new Error(text || 'Failed to update showTour');
        }
    } catch (error: unknown) {
        if (error instanceof Error && error.message.includes('Failed to fetch')) {
            throw new Error('Сервер не доступен. Проверьте подключение к интернету.');
        }
        throw error;
    }
}

export async function patchWorkflowLiked(id: string, liked: boolean): Promise<void> {
    const token = getUserToken();
    if (!token) throw new Error('Not authenticated');
    if (!id) throw new Error('Workflow ID is required');

    try {
        const response = await fetch(apiUrl(`/api/workflows/${id}`), {
            method: 'PATCH',
            headers: {
                'Content-Type': 'application/json',
                Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify({ liked }),
        });
        if (!response.ok) {
            const text = await response.text();
            throw new Error(text || 'Failed to update liked');
        }
    } catch (error: unknown) {
        if (error instanceof Error && error.message.includes('Failed to fetch')) {
            throw new Error('Сервер не доступен. Проверьте подключение к интернету.');
        }
        throw error;
    }
}

export async function updateWorkflowName(id: string, name: string): Promise<void> {
    const token = getUserToken();
    if (!token) {
        throw new Error('Not authenticated');
    }

    if (!id || typeof id !== 'string') {
        throw new Error('Workflow ID is required');
    }

    if (!name || name.trim().length === 0) {
        throw new Error('Workflow name is required');
    }

    try {
        const response = await fetch(apiUrl(`/api/workflows/${id}`), {
            method: 'PATCH',
            headers: {
                Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify({ name: name.trim() }),
        })

        if (!response.ok) {
            const errorText = await response.text();
            let errorMessage = 'Failed to fetch workflow';
            try {
                const errorData = JSON.parse(errorText);
                errorMessage = errorData.error || errorMessage;
            } catch {
                errorMessage = errorText || errorMessage;
            }
            throw new Error(`${errorMessage} (Status: ${response.status})`);
        }
    } catch (error: any) {
        if (error.message.includes('Failed to fetch')) {
            throw new Error('Сервер не доступен. Проверьте подключение к интернету.');
        }
        throw error;
    }
}