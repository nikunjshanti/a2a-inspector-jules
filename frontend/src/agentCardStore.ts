export interface AgentCard {
  alias: string;
  url: string;
}

const STORAGE_KEY = 'a2a-saved-agents';
const LAST_USED_AGENT_KEY = 'a2a-last-used-agent';

export const getSavedAgentCards = (): AgentCard[] => {
  const savedCards = localStorage.getItem(STORAGE_KEY);
  return savedCards ? JSON.parse(savedCards) : [];
};

export const saveAgentCard = (card: AgentCard): boolean => {
  const savedCards = getSavedAgentCards();
  const existingCard = savedCards.find(c => c.url === card.url);

  if (existingCard) {
    return false; // Indicate that the card already exists
  }

  savedCards.push(card);
  localStorage.setItem(STORAGE_KEY, JSON.stringify(savedCards));
  return true;
};

export const deleteAgentCard = (url: string): void => {
  const savedCards = getSavedAgentCards();
  const updatedCards = savedCards.filter(c => c.url !== url);
  localStorage.setItem(STORAGE_KEY, JSON.stringify(updatedCards));
};

export const getLastUsedAgent = (): AgentCard | null => {
  const lastUsed = localStorage.getItem(LAST_USED_AGENT_KEY);
  return lastUsed ? JSON.parse(lastUsed) : null;
};

export const setLastUsedAgent = (card: AgentCard): void => {
  localStorage.setItem(LAST_USED_AGENT_KEY, JSON.stringify(card));
};
