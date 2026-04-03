// Real Estate API Service
const PROPERTIES_API = 'https://velox-ai-agency.github.io/telegram-mini-apps/data/properties.json';

async function fetchProperties() {
    try {
        const response = await fetch(PROPERTIES_API);
        const data = await response.json();
        return data.properties || [];
    } catch (error) {
        console.error('Error fetching properties:', error);
        return [];
    }
}

// Export for use in HTML
window.PropertiesAPI = { fetchProperties };
