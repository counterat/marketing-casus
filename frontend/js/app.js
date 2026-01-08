// Main Application
class MuseumApp {
    constructor() {
        this.currentPage = 'exhibits';
        this.exhibits = [];
        this.favorites = [];
        this.recommendations = [];
        this.init();
    }

    async init() {
        this.setupEventListeners();
        
        if (auth.isAuthenticated()) {
            await this.loadUserData();
            this.showApp();
            await this.loadExhibits();
        } else {
            this.showAuth();
        }
    }

    setupEventListeners() {
        // Auth form toggles
        document.getElementById('showRegister')?.addEventListener('click', (e) => {
            e.preventDefault();
            this.toggleAuthForms();
        });

        document.getElementById('showLogin')?.addEventListener('click', (e) => {
            e.preventDefault();
            this.toggleAuthForms();
        });

        // Form submissions
        document.getElementById('loginFormSubmit')?.addEventListener('submit', (e) => {
            e.preventDefault();
            this.handleLogin();
        });

        document.getElementById('registerFormSubmit')?.addEventListener('submit', (e) => {
            e.preventDefault();
            this.handleRegister();
        });

        // Navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const page = e.target.dataset.page;
                if (page) {
                    this.navigateTo(page);
                }
            });
        });

        // Logout
        document.getElementById('logoutBtn')?.addEventListener('click', (e) => {
            e.preventDefault();
            auth.logout();
        });

        // QR Code modal
        document.getElementById('scanQRBtn')?.addEventListener('click', () => {
            this.showQRModal();
        });

        document.getElementById('closeQRModal')?.addEventListener('click', () => {
            this.hideQRModal();
        });

        document.getElementById('submitQRCode')?.addEventListener('click', () => {
            this.handleQRSubmit();
        });

        // Hamburger menu
        document.getElementById('hamburger')?.addEventListener('click', () => {
            document.getElementById('navMenu').classList.toggle('active');
        });
    }

    showAuth() {
        document.getElementById('authContainer').classList.remove('hidden');
        document.getElementById('appContainer').classList.add('hidden');
        document.getElementById('navbar').classList.remove('visible');
    }

    showApp() {
        document.getElementById('authContainer').classList.add('hidden');
        document.getElementById('appContainer').classList.remove('hidden');
        document.getElementById('navbar').classList.add('visible');
    }

    toggleAuthForms() {
        document.getElementById('loginForm').classList.toggle('hidden');
        document.getElementById('registerForm').classList.toggle('hidden');
    }

    async handleLogin() {
        const token = document.getElementById('loginToken').value;
        
        if (!token) {
            this.showToast('Please enter your token', 'error');
            return;
        }

        this.showLoading();
        auth.login(token);
        
        const result = await this.loadUserData();
        this.hideLoading();
        
        if (result) {
            this.showApp();
            await this.loadExhibits();
            this.showToast('Welcome back!', 'success');
        } else {
            auth.logout();
            this.showToast('Invalid token. Please try again.', 'error');
        }
    }

    async handleRegister() {
        const name = document.getElementById('registerName').value;
        const field_of_work = document.getElementById('registerField').value;
        const age = parseInt(document.getElementById('registerAge').value);
        const city = document.getElementById('registerCity').value;

        if (!name || !field_of_work || !age || !city) {
            this.showToast('Please fill all fields', 'error');
            return;
        }

        this.showLoading();
        
        const result = await api.register({ name, field_of_work, age, city });
        
        this.hideLoading();
        
        if (result.success && result.data.token) {
            auth.login(result.data.token);
            await this.loadUserData();
            this.showApp();
            await this.loadExhibits();
            this.showToast('Account created successfully!', 'success');
        } else {
            this.showToast('Registration failed. Please try again.', 'error');
        }
    }

    async loadUserData() {
        const result = await api.getProfile();
        if (result.success) {
            auth.setUser(result.data);
            return true;
        }
        return false;
    }

    async navigateTo(page) {
        this.currentPage = page;
        
        // Update nav links
        document.querySelectorAll('.nav-link').forEach(link => {
            link.classList.remove('active');
            if (link.dataset.page === page) {
                link.classList.add('active');
            }
        });

        // Update pages
        document.querySelectorAll('.page').forEach(p => {
            p.classList.remove('active');
        });
        document.getElementById(`${page}Page`).classList.add('active');

        // Load page data
        switch(page) {
            case 'exhibits':
                this.loadExhibits();
                break;
            case 'favorites':
                this.loadFavorites();
                break;
            case 'recommendations':
                this.loadRecommendations();
                break;
            case 'profile':
                this.loadProfile();
                break;
        }

        // Close mobile menu
        document.getElementById('navMenu').classList.remove('active');
    }

    async loadExhibits() {
        this.showLoading();
        
        // Load exhibits and favorites in parallel
        const [exhibitsResult, favoritesResult] = await Promise.all([
            api.getExhibits(),
            api.getFavorites()
        ]);
        
        this.hideLoading();

        if (exhibitsResult.success) {
            this.exhibits = exhibitsResult.data;
        } else {
            this.showToast('Failed to load exhibits', 'error');
            return;
        }

        if (favoritesResult.success) {
            this.favorites = Array.isArray(favoritesResult.data) ? favoritesResult.data : [];
        }

        this.renderExhibits();
    }

    renderExhibits() {
        const grid = document.getElementById('exhibitsGrid');
        
        if (this.exhibits.length === 0) {
            grid.innerHTML = `
                <div class="empty-state">
                    <i class="fas fa-images"></i>
                    <h3>No Exhibits Available</h3>
                    <p>Check back later for new exhibits</p>
                </div>
            `;
            return;
        }

        // Create a Set of favorite QR codes for fast lookup
        const favoriteQRCodes = new Set(this.favorites.map(fav => fav.qr_code_id));

        grid.innerHTML = this.exhibits.map(exhibit => {
            const isFavorited = favoriteQRCodes.has(exhibit.qr_code_id);
            const favoritedClass = isFavorited ? 'favorited' : '';
            
            // Handle image_urls as array - use first image if available
            const imageUrl = exhibit.image_urls && Array.isArray(exhibit.image_urls) && exhibit.image_urls.length > 0 
                ? exhibit.image_urls[0] 
                : null;
            
            const imageHtml = imageUrl 
                ? `<img src="${imageUrl}" alt="${exhibit.title}" onerror="this.parentElement.innerHTML='<i class=\\'fas fa-landmark\\'></i>'">`
                : '<i class="fas fa-landmark"></i>';
            
            return `
                <div class="exhibit-card" data-id="${exhibit.id}">
                    <div class="exhibit-image">
                        ${imageHtml}
                    </div>
                    <div class="exhibit-content">
                        <span class="exhibit-section">${exhibit.section.name}</span>
                        <h3 class="exhibit-title">${exhibit.title}</h3>
                        <p class="exhibit-description">${exhibit.description}</p>
                        <div class="exhibit-footer">
                            <span class="exhibit-qr">
                                <i class="fas fa-qrcode"></i> ${exhibit.qr_code_id.substring(0, 8)}...
                            </span>
                            <button class="favorite-btn ${favoritedClass}" data-qr="${exhibit.qr_code_id}">
                                <i class="fas fa-heart"></i>
                            </button>
                        </div>
                    </div>
                </div>
            `;
        }).join('');

        // Add favorite button listeners
        document.querySelectorAll('.favorite-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                this.handleFavorite(btn.dataset.qr, btn);
            });
        });
    }

    async loadFavorites() {
        this.showLoading();
        const result = await api.getFavorites();
        this.hideLoading();

        if (result.success) {
            this.favorites = Array.isArray(result.data) ? result.data : [];
            this.renderFavorites();
        } else {
            this.showToast('Failed to load favorites', 'error');
        }
    }

    renderFavorites() {
        const grid = document.getElementById('favoritesGrid');
        
        if (this.favorites.length === 0) {
            grid.innerHTML = `
                <div class="empty-state">
                    <i class="fas fa-heart"></i>
                    <h3>No Favorites Yet</h3>
                    <p>Start exploring exhibits and add your favorites</p>
                </div>
            `;
            return;
        }

        grid.innerHTML = this.favorites.map(exhibit => {
            // Handle image_urls as array - use first image if available
            const imageUrl = exhibit.image_urls && Array.isArray(exhibit.image_urls) && exhibit.image_urls.length > 0 
                ? exhibit.image_urls[0] 
                : null;
            
            const imageHtml = imageUrl 
                ? `<img src="${imageUrl}" alt="${exhibit.title}" onerror="this.parentElement.innerHTML='<i class=\\'fas fa-landmark\\'></i>'">`
                : '<i class="fas fa-landmark"></i>';
            
            return `
            <div class="exhibit-card" data-id="${exhibit.id}">
                <div class="exhibit-image">
                    ${imageHtml}
                </div>
                <div class="exhibit-content">
                    <span class="exhibit-section">${exhibit.section.name}</span>
                    <h3 class="exhibit-title">${exhibit.title}</h3>
                    <p class="exhibit-description">${exhibit.description}</p>
                    <div class="exhibit-footer">
                        <span class="exhibit-qr">
                            <i class="fas fa-qrcode"></i> ${exhibit.qr_code_id.substring(0, 8)}...
                        </span>
                        <button class="favorite-btn favorited">
                            <i class="fas fa-heart"></i>
                        </button>
                    </div>
                </div>
            </div>
        `;
        }).join('');
    }

    async loadRecommendations() {
        this.showLoading();
        
        // Load both recommendations and insights in parallel
        const [recommendationsResult, insightsResult] = await Promise.all([
            api.getSimilarProfiles(),
            api.getProfileInsights()
        ]);
        
        this.hideLoading();

        if (recommendationsResult.success) {
            this.recommendations = recommendationsResult.data.similar_profiles || [];
        }
        
        // Store insights
        this.profileInsights = null;
        if (insightsResult.success && insightsResult.data.profile_insights) {
            this.profileInsights = insightsResult.data.profile_insights;
        }
        
        this.renderRecommendations();
    }

    renderRecommendations() {
        const list = document.getElementById('recommendationsList');
        let html = '';
        
        // Render Profile Insights first
        if (this.profileInsights) {
            const insights = this.profileInsights;
            
            html += `
                <div class="profile-insights-section">
                    <h2 class="insights-section-title">
                        <i class="fas fa-lightbulb"></i> Your Profile Insights
                    </h2>
                    
                    ${insights.summary ? `
                        <div class="profile-insight-section">
                            <div class="profile-insight-label">Summary</div>
                            <div class="profile-insight-text">${insights.summary}</div>
                        </div>
                    ` : ''}
                    
                    ${insights.archetype ? `
                        <div class="profile-insight-section">
                            <div class="profile-insight-label">Your Archetype</div>
                            <div class="profile-insight-archetype">
                                <strong>${insights.archetype.title}</strong>
                                <p>${insights.archetype.description}</p>
                            </div>
                        </div>
                    ` : ''}
                    
                    ${insights.key_interest_themes && insights.key_interest_themes.length > 0 ? `
                        <div class="profile-insight-section">
                            <div class="profile-insight-label">Key Interest Themes</div>
                            <div class="profile-insight-themes">
                                ${insights.key_interest_themes.map(theme => `
                                    <span class="profile-insight-theme-badge">${theme}</span>
                                `).join('')}
                            </div>
                        </div>
                    ` : ''}
                    
                    ${insights.similar_people && insights.similar_people.length > 0 ? `
                        <div class="profile-insight-section">
                            <div class="profile-insight-label">Similar Historical Figures</div>
                            <div class="profile-insight-people">
                                ${insights.similar_people.map(person => `
                                    <div class="profile-insight-person">
                                        <div class="profile-insight-person-header">
                                            <strong>${person.name}</strong>
                                            <span class="profile-insight-person-field">${person.field}</span>
                                        </div>
                                        <p class="profile-insight-person-reason">${person.similarity_reason}</p>
                                    </div>
                                `).join('')}
                            </div>
                        </div>
                    ` : ''}
                </div>
            `;
        } else {
            // Show message if no insights available
            html += `
                <div class="profile-insights-section">
                    <div class="profile-insights-empty">
                        <i class="fas fa-info-circle"></i>
                        <p>Profile insights will appear here once you favorite some exhibits!</p>
                    </div>
                </div>
            `;
        }
        
        // Add divider before recommendations
        if (this.recommendations.length > 0) {
            html += `
                <div class="recommendations-divider">
                    <h2 class="recommendations-section-title">
                        <i class="fas fa-users"></i> Similar Visitors
                    </h2>
                </div>
            `;
        }
        
        // Render recommendations
        if (this.recommendations.length === 0) {
            html += `
                <div class="empty-state">
                    <i class="fas fa-users"></i>
                    <h3>No Recommendations Yet</h3>
                    <p>Favorite more exhibits to find people with similar interests</p>
                </div>
            `;
        } else {
            html += this.recommendations.map(rec => {
                const profile = rec.profile;
                const initials = profile.name.split(' ').map(n => n[0]).join('').toUpperCase();
                
                return `
                    <div class="recommendation-card">
                        <div class="recommendation-avatar">${initials}</div>
                        <div class="recommendation-info">
                            <h3 class="recommendation-name">${profile.name}</h3>
                            <p class="recommendation-details">
                                <i class="fas fa-briefcase"></i> ${profile.field_of_work} • 
                                <i class="fas fa-map-marker-alt"></i> ${profile.city} • 
                                <i class="fas fa-birthday-cake"></i> ${profile.age} years old
                            </p>
                            <div class="recommendation-scores">
                                <span class="recommendation-score">
                                    <i class="fas fa-star"></i>
                                    ${rec.similarity_score} points
                                </span>
                                <span class="recommendation-percentage">
                                    <i class="fas fa-percent"></i>
                                    ${rec.similarity_percentage}% match
                                </span>
                            </div>
                        </div>
                    </div>
                `;
            }).join('');
        }
        
        list.innerHTML = html;
    }

    loadProfile() {
        const card = document.getElementById('profileCard');
        const user = auth.getUser();
        
        if (!user) {
            card.innerHTML = '<p>Failed to load profile</p>';
            return;
        }

        const initials = user.name.split(' ').map(n => n[0]).join('').toUpperCase();
        
        card.innerHTML = `
            <div class="profile-avatar">${initials}</div>
            <div class="profile-info">
                <h2 class="profile-name">${user.name}</h2>
                <div class="profile-details">
                    <div class="profile-detail">
                        <div class="profile-detail-label">Field of Work</div>
                        <div class="profile-detail-value">${user.field_of_work}</div>
                    </div>
                    <div class="profile-detail">
                        <div class="profile-detail-label">Age</div>
                        <div class="profile-detail-value">${user.age} years</div>
                    </div>
                    <div class="profile-detail">
                        <div class="profile-detail-label">City</div>
                        <div class="profile-detail-value">${user.city}</div>
                    </div>
                    <div class="profile-detail">
                        <div class="profile-detail-label">Member Since</div>
                        <div class="profile-detail-value">${new Date(user.created_at).toLocaleDateString()}</div>
                    </div>
                </div>
                <div class="profile-token">
                    <div class="profile-token-label">Your Access Token</div>
                    <div class="profile-token-value">${auth.getToken()}</div>
                </div>
            </div>
        `;
    }

    async handleFavorite(qrCodeId, buttonElement = null) {
        // Check if already favorited
        const isFavorited = this.favorites.some(fav => fav.qr_code_id === qrCodeId);
        
        if (isFavorited) {
            this.showToast('Already in favorites!', 'warning');
            return;
        }

        this.showLoading();
        const result = await api.favoriteExhibit(qrCodeId);
        this.hideLoading();

        if (result.success) {
            this.showToast('Added to favorites!', 'success');
            
            // Update button appearance
            if (buttonElement) {
                buttonElement.classList.add('favorited');
            }
            
            // Add to local favorites list
            const exhibit = this.exhibits.find(e => e.qr_code_id === qrCodeId);
            if (exhibit) {
                this.favorites.push(exhibit);
            }
            
            // Reload exhibits to update all buttons
            await this.loadExhibits();
        } else {
            this.showToast('Failed to add favorite', 'error');
        }
    }

    showQRModal() {
        document.getElementById('qrModal').classList.add('show');
        
        // Initialize QR scanner
        qrScanner.init(async (qrCodeData) => {
            // Auto-submit when QR code is scanned
            this.hideQRModal();
            await this.handleFavorite(qrCodeData);
        });
    }

    async hideQRModal() {
        // Stop camera if running
        await qrScanner.cleanup();
        
        document.getElementById('qrModal').classList.remove('show');
        document.getElementById('qrCodeInput').value = '';
    }

    async handleQRSubmit() {
        const qrCode = document.getElementById('qrCodeInput').value;
        
        if (!qrCode) {
            this.showToast('Please enter a QR code', 'error');
            return;
        }

        await this.hideQRModal();
        await this.handleFavorite(qrCode);
    }

    showLoading() {
        document.getElementById('loadingSpinner').classList.remove('hidden');
    }

    hideLoading() {
        document.getElementById('loadingSpinner').classList.add('hidden');
    }

    showToast(message, type = 'success') {
        const toast = document.getElementById('toast');
        const messageEl = document.getElementById('toastMessage');
        
        messageEl.textContent = message;
        toast.className = `toast ${type}`;
        toast.classList.remove('hidden');
        
        setTimeout(() => {
            toast.classList.add('hidden');
        }, 3000);
    }
}

// Initialize app when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new MuseumApp();
});

