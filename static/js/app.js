/**
 * NAMASTE/ICD-11 TM2 Mapping Viewer - Frontend JavaScript
 * Handles API calls, pagination, search, modal, and chatbot functionality
 */

// Configuration
const API_BASE_URL = 'http://localhost:5000';
const ITEMS_PER_PAGE = 15;

// Global state
let currentPage = 1;
let currentSearchQuery = '';
let currentSystemFilter = '';
let isSearchMode = false;

// DOM Elements
const elements = {
    statsGrid: document.getElementById('statsGrid'),
    searchInput: document.getElementById('searchInput'),
    searchBtn: document.getElementById('searchBtn'),
    clearSearchBtn: document.getElementById('clearSearchBtn'),
    systemFilter: document.getElementById('systemFilter'),
    mappingsTableBody: document.getElementById('mappingsTableBody'),
    pagination: document.getElementById('pagination'),
    tableInfo: document.getElementById('tableInfo'),
    modalOverlay: document.getElementById('modalOverlay'),
    modalBody: document.getElementById('modalBody'),
    modalClose: document.getElementById('modalClose'),
    loadingOverlay: document.getElementById('loadingOverlay'),
    chatbotContainer: document.getElementById('chatbotContainer'),
    chatbotHeader: document.getElementById('chatbotHeader'),
    chatbotToggle: document.getElementById('chatbotToggle'),
    chatMessages: document.getElementById('chatMessages'),
    chatInput: document.getElementById('chatInput'),
    sendChatBtn: document.getElementById('sendChatBtn')
};

/**
 * Utility Functions
 */

// Show loading overlay
function showLoading() {
    elements.loadingOverlay.style.display = 'flex';
}

// Hide loading overlay
function hideLoading() {
    elements.loadingOverlay.style.display = 'none';
}

// Format date for display
function formatDate(dateString) {
    if (!dateString) return 'N/A';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

// Truncate text for table display
function truncateText(text, maxLength = 50) {
    if (!text) return 'N/A';
    return text.length > maxLength ? text.substring(0, maxLength) + '...' : text;
}

// Show error message
function showError(message) {
    console.error('Error:', message);
    // You can implement a toast notification here
    alert('Error: ' + message);
}

/**
 * API Functions
 */

// Generic API call function
async function apiCall(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('API call failed:', error);
        throw error;
    }
}

// Fetch statistics
async function fetchStats() {
    try {
        const data = await apiCall('/counts');
        return data;
    } catch (error) {
        showError('Failed to fetch statistics');
        return null;
    }
}

// Fetch mappings with pagination and optional system filter
async function fetchMappings(page = 1, systemFilter = '') {
    try {
        let url = `/mappings?page=${page}`;
        if (systemFilter) {
            url += `&system=${encodeURIComponent(systemFilter)}`;
        }
        const data = await apiCall(url);
        return data;
    } catch (error) {
        showError('Failed to fetch mappings');
        return null;
    }
}

// Search mappings with optional system filter
async function searchMappings(query, page = 1, systemFilter = '') {
    try {
        let url = `/search?q=${encodeURIComponent(query)}&page=${page}`;
        if (systemFilter) {
            url += `&system=${encodeURIComponent(systemFilter)}`;
        }
        const data = await apiCall(url);
        return data;
    } catch (error) {
        showError('Failed to search mappings');
        return null;
    }
}

// Fetch mapping details
async function fetchMappingDetails(id) {
    try {
        const data = await apiCall(`/mappings/${id}`);
        return data;
    } catch (error) {
        showError('Failed to fetch mapping details');
        return null;
    }
}

// Chat with Gemini AI
async function chatWithGemini(message) {
    try {
        const data = await apiCall(`/chat/gemini?message=${encodeURIComponent(message)}`);
        return data;
    } catch (error) {
        showError('Failed to get response from Gemini AI');
        return null;
    }
}

/**
 * UI Rendering Functions
 */

// Render statistics cards
function renderStats(statsData) {
    if (!statsData || !statsData.data) {
        elements.statsGrid.innerHTML = '<div class="stats-card"><div class="stats-content"><h3>Error</h3><p>Failed to load stats</p></div></div>';
        return;
    }

    const { data: systemCounts, total_mappings } = statsData;
    
    // Create total card
    let cardsHTML = `
        <div class="stats-card">
            <div class="stats-icon">
                <i class="fas fa-database"></i>
            </div>
            <div class="stats-content">
                <h3>${total_mappings.toLocaleString()}</h3>
                <p>Total Mappings</p>
            </div>
        </div>
    `;
    
    // Create system-specific cards
    const systemIcons = {
        'Ayurveda': 'fas fa-leaf',
        'Unani': 'fas fa-mortar-pestle',
        'Siddha': 'fas fa-seedling',
        'Homeopathy': 'fas fa-prescription-bottle',
        'Yoga': 'fas fa-person-praying',
        'default': 'fas fa-chart-bar'
    };
    
    systemCounts.forEach(system => {
        const icon = systemIcons[system.ayush_system] || systemIcons.default;
        cardsHTML += `
            <div class="stats-card">
                <div class="stats-icon">
                    <i class="${icon}"></i>
                </div>
                <div class="stats-content">
                    <h3>${system.count.toLocaleString()}</h3>
                    <p>${system.ayush_system || 'Unknown System'}</p>
                </div>
            </div>
        `;
    });
    
    elements.statsGrid.innerHTML = cardsHTML;
}

// Render mappings table
function renderMappingsTable(mappingsData) {
    if (!mappingsData || !mappingsData.data) {
        elements.mappingsTableBody.innerHTML = `
            <tr>
                <td colspan="7" class="loading-cell">
                    <i class="fas fa-exclamation-triangle"></i>
                    Failed to load mappings
                </td>
            </tr>
        `;
        return;
    }

    const { data: mappings, pagination } = mappingsData;
    
    if (mappings.length === 0) {
        elements.mappingsTableBody.innerHTML = `
            <tr>
                <td colspan="7" class="loading-cell">
                    <i class="fas fa-search"></i>
                    No mappings found
                </td>
            </tr>
        `;
        updateTableInfo(0, 0, 0);
        return;
    }
    
    let tableHTML = '';
    mappings.forEach(mapping => {
        tableHTML += `
            <tr onclick="showMappingDetails(${mapping.id})" class="mapping-row" data-id="${mapping.id}">
                <td>${mapping.id}</td>
                <td>${truncateText(mapping.ayush_term)}</td>
                <td>${truncateText(mapping.ayush_system)}</td>
                <td>${truncateText(mapping.modern_correlate)}</td>
                <td>${truncateText(mapping.icd_10_code)}</td>
                <td>${truncateText(mapping.icd_11_code)}</td>
                <td>
                    <button class="view-btn" onclick="event.stopPropagation(); showMappingDetails(${mapping.id})">
                        <i class="fas fa-eye"></i> View
                    </button>
                </td>
            </tr>
        `;
    });
    
    elements.mappingsTableBody.innerHTML = tableHTML;
    
    // Update pagination and table info
    renderPagination(pagination);
    updateTableInfo(pagination.current_page, pagination.per_page, pagination.total_records);
}

// Render pagination
function renderPagination(pagination) {
    if (!pagination) {
        elements.pagination.innerHTML = '';
        return;
    }
    
    const { current_page, total_pages, has_prev, has_next } = pagination;
    
    let paginationHTML = '';
    
    // Previous button
    paginationHTML += `
        <button ${!has_prev ? 'disabled' : ''} onclick="changePage(${current_page - 1})">
            <i class="fas fa-chevron-left"></i> Previous
        </button>
    `;
    
    // Page numbers
    const startPage = Math.max(1, current_page - 2);
    const endPage = Math.min(total_pages, current_page + 2);
    
    if (startPage > 1) {
        paginationHTML += `<button onclick="changePage(1)">1</button>`;
        if (startPage > 2) {
            paginationHTML += `<span>...</span>`;
        }
    }
    
    for (let i = startPage; i <= endPage; i++) {
        paginationHTML += `
            <button ${i === current_page ? 'class="active"' : ''} onclick="changePage(${i})">
                ${i}
            </button>
        `;
    }
    
    if (endPage < total_pages) {
        if (endPage < total_pages - 1) {
            paginationHTML += `<span>...</span>`;
        }
        paginationHTML += `<button onclick="changePage(${total_pages})">${total_pages}</button>`;
    }
    
    // Next button
    paginationHTML += `
        <button ${!has_next ? 'disabled' : ''} onclick="changePage(${current_page + 1})">
            Next <i class="fas fa-chevron-right"></i>
        </button>
    `;
    
    elements.pagination.innerHTML = paginationHTML;
}

// Update table info
function updateTableInfo(currentPage, perPage, totalRecords) {
    const start = totalRecords === 0 ? 0 : (currentPage - 1) * perPage + 1;
    const end = Math.min(currentPage * perPage, totalRecords);
    
    let infoText = `Showing ${start}-${end} of ${totalRecords.toLocaleString()} mappings`;
    
    if (isSearchMode && currentSearchQuery) {
        infoText += ` (filtered by "${currentSearchQuery}")`;
    }
    
    elements.tableInfo.textContent = infoText;
}

/**
 * Modal Functions
 */

// Show mapping details in modal
async function showMappingDetails(mappingId) {
    showLoading();
    
    const detailsData = await fetchMappingDetails(mappingId);
    
    hideLoading();
    
    if (!detailsData || !detailsData.data) {
        showError('Failed to load mapping details');
        return;
    }
    
    const mapping = detailsData.data;
    
    const modalHTML = `
        <div class="detail-item">
            <div class="detail-label">Mapping ID</div>
            <div class="detail-value">${mapping.id}</div>
        </div>
        <div class="detail-item">
            <div class="detail-label">AYUSH Term</div>
            <div class="detail-value">${mapping.ayush_term || 'N/A'}</div>
        </div>
        <div class="detail-item">
            <div class="detail-label">AYUSH System</div>
            <div class="detail-value">${mapping.ayush_system || 'N/A'}</div>
        </div>
        <div class="detail-item">
            <div class="detail-label">Modern Correlate</div>
            <div class="detail-value">${mapping.modern_correlate || 'N/A'}</div>
        </div>
        <div class="detail-item">
            <div class="detail-label">ICD-10 Code</div>
            <div class="detail-value">${mapping.icd_10_code || 'N/A'}</div>
        </div>
        <div class="detail-item">
            <div class="detail-label">ICD-11 Code</div>
            <div class="detail-value">${mapping.icd_11_code || 'N/A'}</div>
        </div>
    `;
    
    elements.modalBody.innerHTML = modalHTML;
    elements.modalOverlay.classList.add('active');
}

// Close modal
function closeModal() {
    elements.modalOverlay.classList.remove('active');
}

/**
 * Search Functions
 */

// Perform search
async function performSearch(query = null, page = 1) {
    const searchQuery = query !== null ? query : elements.searchInput.value.trim();
    const systemFilter = elements.systemFilter.value;
    
    if (!searchQuery && !systemFilter) {
        clearSearch();
        return;
    }
    
    showLoading();
    
    currentSearchQuery = searchQuery;
    currentSystemFilter = systemFilter;
    currentPage = page;
    isSearchMode = true;
    
    let searchData;
    if (searchQuery) {
        searchData = await searchMappings(searchQuery, page, systemFilter);
    } else {
        // Just filtering by system
        searchData = await fetchMappings(page, systemFilter);
    }
    
    hideLoading();
    
    if (searchData) {
        renderMappingsTable(searchData);
        elements.clearSearchBtn.style.display = 'inline-block';
    }
}

// Clear search
async function clearSearch() {
    elements.searchInput.value = '';
    elements.systemFilter.value = '';
    elements.clearSearchBtn.style.display = 'none';
    currentSearchQuery = '';
    currentSystemFilter = '';
    isSearchMode = false;
    currentPage = 1;
    
    await loadMappings(1);
}

/**
 * Pagination Functions
 */

// Change page
async function changePage(page) {
    if (page < 1) return;
    
    currentPage = page;
    
    if (isSearchMode && (currentSearchQuery || currentSystemFilter)) {
        await performSearch(currentSearchQuery, page);
    } else {
        await loadMappings(page, currentSystemFilter);
    }
}

/**
 * Chatbot Functions
 */

// Toggle chatbot
function toggleChatbot() {
    elements.chatbotContainer.classList.toggle('minimized');
    const icon = elements.chatbotToggle.querySelector('i');
    icon.classList.toggle('fa-chevron-down');
    icon.classList.toggle('fa-chevron-up');
}

// Add message to chat
function addChatMessage(message, isUser = false) {
    const messageHTML = `
        <div class="message ${isUser ? 'user-message' : 'bot-message'}">
            <div class="message-content">
                <div class="message-icon">
                    <i class="fas ${isUser ? 'fa-user' : 'fa-robot'}"></i>
                </div>
                <div class="message-text">${message}</div>
            </div>
        </div>
    `;
    
    elements.chatMessages.insertAdjacentHTML('beforeend', messageHTML);
    elements.chatMessages.scrollTop = elements.chatMessages.scrollHeight;
}

// Send chat message
async function sendChatMessage() {
    const message = elements.chatInput.value.trim();
    
    if (!message) return;
    
    // Add user message
    addChatMessage(message, true);
    elements.chatInput.value = '';
    
    // Add typing indicator
    addChatMessage('<i class="fas fa-spinner fa-spin"></i> Analyzing...', false);
    
    try {
        // Call Gemini AI for medical consultation
        const geminiData = await chatWithGemini(message);
        
        // Remove typing indicator
        const messages = elements.chatMessages.querySelectorAll('.message');
        const lastMessage = messages[messages.length - 1];
        lastMessage.remove();
        
        if (geminiData && geminiData.response) {
            // Format Gemini response with proper line breaks
            const formattedResponse = geminiData.response.replace(/\n/g, '<br>');
            addChatMessage(formattedResponse, false);
        } else if (geminiData && geminiData.fallback) {
            // Show fallback message if Gemini failed
            addChatMessage(geminiData.fallback, false);
        } else {
            // Generic error response
            addChatMessage('Sorry, I encountered an issue. Please try rephrasing your question or consult with a healthcare professional.', false);
        }
        
    } catch (error) {
        // Remove typing indicator
        const messages = elements.chatMessages.querySelectorAll('.message');
        const lastMessage = messages[messages.length - 1];
        lastMessage.remove();
        
        addChatMessage('Sorry, I encountered an error while processing your request. Please try again later.', false);
    }
}


/**
 * Data Loading Functions
 */

// Load statistics
async function loadStats() {
    const statsData = await fetchStats();
    if (statsData) {
        renderStats(statsData);
    }
}

// Load mappings
async function loadMappings(page = 1, systemFilter = '') {
    showLoading();
    
    currentPage = page;
    currentSystemFilter = systemFilter;
    const mappingsData = await fetchMappings(page, systemFilter);
    
    hideLoading();
    
    if (mappingsData) {
        renderMappingsTable(mappingsData);
    }
}

/**
 * Event Listeners
 */

// Search functionality
elements.searchBtn.addEventListener('click', () => performSearch());
elements.clearSearchBtn.addEventListener('click', clearSearch);
elements.searchInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        performSearch();
    }
});

// System filter functionality
elements.systemFilter.addEventListener('change', () => {
    performSearch();
});

// Modal functionality
elements.modalClose.addEventListener('click', closeModal);
elements.modalOverlay.addEventListener('click', (e) => {
    if (e.target === elements.modalOverlay) {
        closeModal();
    }
});

// Chatbot functionality
elements.chatbotHeader.addEventListener('click', toggleChatbot);
elements.sendChatBtn.addEventListener('click', sendChatMessage);
elements.chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendChatMessage();
    }
});

// Escape key to close modal
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        closeModal();
    }
});

/**
 * Initialization
 */

// Initialize the application
async function initApp() {
    console.log('Initializing NAMASTE/ICD-11 TM2 Mapping Viewer...');
    
    // Load initial data
    await Promise.all([
        loadStats(),
        loadMappings(1)
    ]);
    
    console.log('Application initialized successfully!');
}

// Start the application when DOM is loaded
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initApp);
} else {
    initApp();
}

// Make functions globally available for onclick handlers
window.showMappingDetails = showMappingDetails;
window.changePage = changePage;
