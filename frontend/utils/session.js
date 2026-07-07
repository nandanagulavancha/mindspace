import axios from 'axios';
import { getOrCreateUserId } from './user'; 

export const createSessionIdOnBackend = async () => {
    const userId = getOrCreateUserId();
    
    try {
        const res = await axios.post('http://localhost:8000/api/chat/session', {
            user_id: userId
        });
        
        const newSessionId = res.data.session_id;
        localStorage.setItem("session_id", newSessionId);
        return newSessionId;
    } catch (error) {
        console.error("Error creating session on backend:", error);
        return null;
    }
};

export const getLocalSessionId = () => {
    return localStorage.getItem("session_id");
};


export const getOrCreateSessionId = () => {
  let sessionId = localStorage.getItem("session_id");

  if (!sessionId) {
    sessionId = createSessionId();
    localStorage.setItem("session_id", sessionId);
  }

  return sessionId;
};

export const startNewSession = () => {
  const newSession = createSessionId();
  localStorage.setItem("session_id", newSession);
  return newSession;
};