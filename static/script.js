// CrepixAI JavaScript - Interactive Startup Assistant
class CrepixAI {
    constructor() {
        this.currentIdeas = [];
        this.initializeEventListeners();
    }

    initializeEventListeners() {
        // Generate Ideas Button
        document.getElementById('generateIdeas').addEventListener('click', () => {
            this.generateIdeas();
        });

        // Create Brand Button
        document.getElementById('createBrand').addEventListener('click', () => {
            this.createBrand();
        });

        // Generate Strategy Button
        document.getElementById('generateStrategy').addEventListener('click', () => {
            this.generateStrategy();
        });

        // Refine Idea Button
        document.getElementById('refineIdea').addEventListener('click', () => {
            this.refineIdea();
        });

        // Action Buttons
        document.getElementById('showBrandSection').addEventListener('click', () => {
            this.showSection('brandSection');
        });

        document.getElementById('showStrategySection').addEventListener('click', () => {
            this.showSection('strategySection');
        });

        document.getElementById('showRefinementSection').addEventListener('click', () => {
            this.showSection('refinementSection');
        });

        // Enter key support for inputs
        document.getElementById('topic').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.generateIdeas();
        });

        document.getElementById('businessName').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.createBrand();
        });
    }

    async generateIdeas() {
        const topic = document.getElementById('topic').value.trim();
        const industry = document.getElementById('industry').value.trim();

        if (!topic) {
            this.showNotification('Please enter a topic or area of interest!', 'error');
            return;
        }

        this.showLoading(true);
        
        try {
            const response = await fetch('/generate_ideas', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ topic, industry })
            });

            const data = await response.json();
            
            if (data.success) {
                this.currentIdeas = data.ideas;
                this.displayIdeas(data.ideas);
                this.showActionButtons();
                this.showNotification(data.message, 'success');
            } else {
                this.showNotification('Failed to generate ideas. Please try again.', 'error');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showNotification('Network error. Please check your connection.', 'error');
        } finally {
            this.showLoading(false);
        }
    }

    displayIdeas(ideas) {
        const container = document.getElementById('ideasContainer');
        const resultsSection = document.getElementById('results');
        
        container.innerHTML = '';
        
        ideas.forEach((idea, index) => {
            const ideaCard = document.createElement('div');
            ideaCard.className = 'idea-card';
            ideaCard.innerHTML = `
                <h4>💡 ${idea.name}</h4>
                <p>${idea.description}</p>
                <div class="target-audience">🎯 ${idea.target_audience}</div>
                <div class="monetization">💰 ${idea.monetization}</div>
            `;
            container.appendChild(ideaCard);
        });

        // Update strategy dropdown
        this.updateStrategyDropdown(ideas);
        
        resultsSection.style.display = 'block';
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }

    updateStrategyDropdown(ideas) {
        const select = document.getElementById('businessIdea');
        select.innerHTML = '<option value="">Choose an idea...</option>';
        
        ideas.forEach((idea, index) => {
            const option = document.createElement('option');
            option.value = idea.name;
            option.textContent = idea.name;
            select.appendChild(option);
        });
    }

    async createBrand() {
        const businessName = document.getElementById('businessName').value.trim();

        if (!businessName) {
            this.showNotification('Please enter a business name!', 'error');
            return;
        }

        this.showLoading(true);
        
        try {
            const response = await fetch('/create_brand', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ business_name: businessName })
            });

            const data = await response.json();
            
            if (data.success) {
                this.displayBrandIdentity(data.brand);
                this.showNotification('Brand identity created successfully!', 'success');
            } else {
                this.showNotification('Failed to create brand identity.', 'error');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showNotification('Network error. Please check your connection.', 'error');
        } finally {
            this.showLoading(false);
        }
    }

    displayBrandIdentity(brand) {
        const container = document.getElementById('brandContainer');
        
        container.innerHTML = `
            <div class="brand-identity">
                <div class="brand-item">
                    <h5>🎨 Brand Name</h5>
                    <p><strong>${brand.name}</strong></p>
                </div>
                <div class="brand-item">
                    <h5>💬 Tagline</h5>
                    <p>"${brand.tagline}"</p>
                </div>
                <div class="brand-item">
                    <h5>🎨 Color Palette</h5>
                    <p><strong>Mood:</strong> ${brand.colors.mood}</p>
                    <div class="color-palette">
                        <div class="color-swatch" style="background-color: ${brand.colors.primary}" title="Primary"></div>
                        <div class="color-swatch" style="background-color: ${brand.colors.secondary}" title="Secondary"></div>
                        <div class="color-swatch" style="background-color: ${brand.colors.accent}" title="Accent"></div>
                    </div>
                </div>
                <div class="brand-item">
                    <h5>✍️ Typography</h5>
                    <p>${brand.typography}</p>
                </div>
                <div class="brand-item">
                    <h5>🎭 Logo Mood</h5>
                    <p>${brand.logo_mood}</p>
                </div>
                <div class="brand-item">
                    <h5>🗣️ Brand Voice</h5>
                    <p>${brand.brand_voice}</p>
                </div>
            </div>
        `;
    }

    async generateStrategy() {
        const businessIdea = document.getElementById('businessIdea').value;

        if (!businessIdea) {
            this.showNotification('Please select a business idea!', 'error');
            return;
        }

        this.showLoading(true);
        
        try {
            const response = await fetch('/generate_strategy', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ business_idea: businessIdea })
            });

            const data = await response.json();
            
            if (data.success) {
                this.displayStrategy(data.strategy);
                this.showNotification('Strategy generated successfully!', 'success');
            } else {
                this.showNotification('Failed to generate strategy.', 'error');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showNotification('Network error. Please check your connection.', 'error');
        } finally {
            this.showLoading(false);
        }
    }

    displayStrategy(strategy) {
        const container = document.getElementById('strategyContainer');
        
        container.innerHTML = `
            <div class="strategy-item">
                <h5>💰 Monetization Model</h5>
                <p>${strategy.monetization}</p>
            </div>
            <div class="strategy-item">
                <h5>📈 Marketing Strategy</h5>
                <p>${strategy.marketing}</p>
            </div>
            <div class="strategy-item">
                <h5>🚀 3-Step Action Roadmap</h5>
                <ul class="roadmap">
                    ${strategy.roadmap.map(step => `<li>${step}</li>`).join('')}
                </ul>
            </div>
        `;
    }

    async refineIdea() {
        const originalIdea = document.getElementById('originalIdea').value.trim();
        const improvements = document.getElementById('improvements').value.trim();

        if (!originalIdea || !improvements) {
            this.showNotification('Please fill in both fields!', 'error');
            return;
        }

        this.showLoading(true);
        
        try {
            const response = await fetch('/refine', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ 
                    original_idea: originalIdea,
                    improvements: improvements
                })
            });

            const data = await response.json();
            
            if (data.success) {
                this.displayRefinement(data.refined);
                this.showNotification('Idea refined successfully!', 'success');
            } else {
                this.showNotification('Failed to refine idea.', 'error');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showNotification('Network error. Please check your connection.', 'error');
        } finally {
            this.showLoading(false);
        }
    }

    displayRefinement(refined) {
        const container = document.getElementById('refinementContainer');
        
        container.innerHTML = `
            <div class="refined-idea">
                <h5>✨ Refined Version</h5>
                <p><strong>Original:</strong> ${refined.original}</p>
                <p><strong>Refined:</strong> ${refined.refined_version}</p>
                <p><strong>Reasoning:</strong> ${refined.reasoning}</p>
            </div>
        `;
    }

    showSection(sectionId) {
        const section = document.getElementById(sectionId);
        section.style.display = 'block';
        section.scrollIntoView({ behavior: 'smooth' });
    }

    showActionButtons() {
        document.getElementById('showBrandSection').style.display = 'inline-flex';
        document.getElementById('showStrategySection').style.display = 'inline-flex';
        document.getElementById('showRefinementSection').style.display = 'inline-flex';
    }

    showLoading(show) {
        const overlay = document.getElementById('loadingOverlay');
        overlay.style.display = show ? 'flex' : 'none';
    }

    showNotification(message, type = 'info') {
        // Create notification element
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.innerHTML = `
            <div class="notification-content">
                <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'exclamation-circle' : 'info-circle'}"></i>
                <span>${message}</span>
            </div>
        `;

        // Add styles
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: ${type === 'success' ? '#10b981' : type === 'error' ? '#ef4444' : '#6366f1'};
            color: white;
            padding: 15px 20px;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
            z-index: 1001;
            animation: slideInRight 0.3s ease-out;
            max-width: 400px;
        `;

        // Add animation styles
        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideInRight {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
            .notification-content {
                display: flex;
                align-items: center;
                gap: 10px;
            }
        `;
        document.head.appendChild(style);

        document.body.appendChild(notification);

        // Auto remove after 4 seconds
        setTimeout(() => {
            notification.style.animation = 'slideInRight 0.3s ease-out reverse';
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
            }, 300);
        }, 4000);
    }
}

// Initialize CrepixAI when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new CrepixAI();
});

// Add some interactive enhancements
document.addEventListener('DOMContentLoaded', () => {
    // Add smooth scrolling to all internal links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Add typing animation to welcome text
    const welcomeText = document.querySelector('.welcome-section h2');
    if (welcomeText) {
        const text = welcomeText.textContent;
        welcomeText.textContent = '';
        let i = 0;
        const typeWriter = () => {
            if (i < text.length) {
                welcomeText.textContent += text.charAt(i);
                i++;
                setTimeout(typeWriter, 50);
            }
        };
        setTimeout(typeWriter, 1000);
    }

    // Add hover effects to cards
    document.addEventListener('mouseover', (e) => {
        if (e.target.closest('.idea-card, .brand-item, .strategy-item')) {
            e.target.closest('.idea-card, .brand-item, .strategy-item').style.transform = 'translateY(-2px)';
        }
    });

    document.addEventListener('mouseout', (e) => {
        if (e.target.closest('.idea-card, .brand-item, .strategy-item')) {
            e.target.closest('.idea-card, .brand-item, .strategy-item').style.transform = 'translateY(0)';
        }
    });
});

