// API Service
class APIService {
    constructor() {
        this.baseURL = CONFIG.API_BASE_URL;
    }

    getHeaders(includeAuth = false) {
        const headers = {
            'Content-Type': 'application/json'
        };
        
        if (includeAuth) {
            const token = localStorage.getItem(CONFIG.STORAGE_KEYS.TOKEN);
            if (token) {
                headers['Authorization'] = `${token}`;
            }
        }
        
        return headers;
    }

    async request(endpoint, options = {}) {
        try {
            const response = await fetch(`${this.baseURL}${endpoint}`, {
                ...options,
                headers: this.getHeaders(options.auth),
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            return { success: true, data };
        } catch (error) {
            console.error('API request failed:', error);
            return { success: false, error: error.message };
        }
    }

    // Auth endpoints
    async register(profileData) {
        return await this.request('/profiles/', {
            method: 'POST',
            body: JSON.stringify(profileData),
            auth: false
        });
    }

    async getProfile() {
        return await this.request('/profiles/1/', {
            method: 'GET',
            auth: true
        });
    }

    // Exhibits endpoints
    async getExhibits() {
        return await this.request('/exhibits/', {
            method: 'GET',
            auth: true
        });
    }

    async favoriteExhibit(qrCodeId) {
        return await this.request('/exhibits/favorite/', {
            method: 'POST',
            body: JSON.stringify({ qr_code_id: qrCodeId }),
            auth: true
        });
    }

    async getFavorites() {
        return await this.request('/exhibits/1/', {
            method: 'GET',
            auth: true
        });
    }

    // Recommendations endpoint
    async getSimilarProfiles() {
        return await this.request('/profiles/similar_profiles/', {
            method: 'GET',
            auth: true
        });
    }

    // Profile insights endpoint
    async getProfileInsights() {
        return await this.request('/profiles/profile_insights/', {
            method: 'GET',
            auth: true
        });
    }
}

// Global API instance
const api = new APIService();

