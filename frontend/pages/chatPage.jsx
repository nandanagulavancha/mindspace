import React, { useState, useEffect } from 'react';
import ChatWindow from '../components/chatwindow';
import ChatInput from '../components/chatInput';
import { createSessionIdOnBackend, getLocalSessionId } from '../utils/session';
import { getOrCreateUserId } from '../utils/user';
import Sidebar from "../components/Sidebar";
import axios from 'axios';

const ChatPage = () => {
    const defaultGreeting = { text: "Hi, I'm here with you. How are you feeling today?", sender: "ai" };

    const [messages, setMessages] = useState([defaultGreeting]);
    const [loading, setLoading] = useState(false);
    const [sessionId, setSessionId] = useState(getLocalSessionId());
    
    // NEW: Add state to hold the list of all sessions
    const [sessions, setSessions] = useState([]);

    // NEW: Create a helper function to fetch sessions from the backend
    const loadSessions = async () => {
        try {
            const userId = getOrCreateUserId();
            const res = await axios.get(`http://localhost:8000/api/chat/sessions/${userId}`);
            if (res.data.sessions) {
                setSessions(res.data.sessions);
            }
        } catch (error) {
            console.error("Error loading sessions:", error);
        }
    };

    useEffect(() => {
        const initSession = async () => {
            let currentId = getLocalSessionId();
            if (!currentId) {
                currentId = await createSessionIdOnBackend();
                if (currentId) setSessionId(currentId);
            }
            // Fetch the sessions list once the component mounts
            loadSessions();
        };
        initSession();
    }, []);

    useEffect(() => {
        if (!sessionId) return; 

        const loadHist = async () => {
            try {
                const res = await axios.get(`http://localhost:8000/api/chat/history/${sessionId}`);
                if (res.data.messages && res.data.messages.length > 0) {
                    setMessages(res.data.messages);
                } else {
                    setMessages([defaultGreeting]);
                }
            } catch (error) {
                console.error("Error loading chat history:", error);
            }
        };

        loadHist();
    }, [sessionId]);

    const handleNewSession = async () => {
        setLoading(true);
        const newSessionId = await createSessionIdOnBackend();
        if (newSessionId) {
            setSessionId(newSessionId);
            setMessages([defaultGreeting]);
            // NEW: Refresh the sidebar list to include the newly created session
            loadSessions(); 
        }
        setLoading(false);
    }

    const handleSelectSession = (id) => {
        localStorage.setItem("session_id", id);
        setSessionId(id);
    }

    const handleSend = async (userMessage) => {
        if (!sessionId) return;

        const newMessages = [...messages, { text: userMessage, sender: 'user' }];
        setMessages(newMessages);
        setLoading(true);

        try {
            const res = await axios.post(
                'http://localhost:8000/api/chat',
                {
                    message: userMessage,
                    user_id: getOrCreateUserId(),
                    session_id: sessionId   
                }
            );

            setMessages([
                ...newMessages,
                { text: res.data.response, sender: 'ai' }
            ]);

        } catch (error) {
            console.error("Error sending message:", error);
        } finally {
            setLoading(false);
        }
    }

    return (
        <div style={styles.container}>
            <Sidebar
                sessions={sessions} /* NEW: Pass the sessions array to the Sidebar */
                onSelectSession={handleSelectSession}
                activeSession={sessionId}
                onNewSession={handleNewSession}
            />
            
            <div style={styles.mainWrapper}>
                <div style={styles.header}>
                    <h2 style={styles.headerTitle}>AI Assistant</h2>
                    <span style={styles.statusIndicator}></span>
                </div>

                <div style={styles.chatArea}>
                    <ChatWindow messages={messages} loading={loading} />
                </div>
                
                <div style={styles.inputArea}>
                    <ChatInput onsend={handleSend} loading={loading} />
                </div>
            </div>
        </div>
    )
}

// Inline styles extracted for cleaner JSX
const styles = {
    container: {
        display: 'flex',
        flexDirection: 'row', // Places Sidebar and Chat Area side-by-side
        height: '100vh',
        width: '100vw',
        backgroundColor: '#F3F4F6', // Soft modern gray
        fontFamily: '"Inter", "Segoe UI", Roboto, Helvetica, Arial, sans-serif',
        overflow: 'hidden'
    },
    mainWrapper: {
        flex: 1, // Takes up the remaining space next to the sidebar
        display: 'flex',
        flexDirection: 'column',
        backgroundColor: '#FFFFFF',
        borderLeft: '1px solid #E5E7EB', // Separator between sidebar and chat
        boxShadow: '-4px 0 15px rgba(0, 0, 0, 0.02)',
    },
    header: {
        display: 'flex',
        alignItems: 'center',
        padding: '16px 24px',
        borderBottom: '1px solid #E5E7EB',
        backgroundColor: '#FFFFFF',
        zIndex: 10,
    },
    headerTitle: {
        margin: 0,
        fontSize: '1.25rem',
        fontWeight: 600,
        color: '#111827',
    },
    statusIndicator: {
        width: '8px',
        height: '8px',
        backgroundColor: '#10B981', // Emerald green dot
        borderRadius: '50%',
        marginLeft: '10px',
        marginTop: '3px'
    },
    chatArea: {
        flex: 1, // Stretches to push the input box to the bottom
        overflowY: 'auto', // Ensures only the chat messages scroll
        padding: '24px',
        backgroundColor: '#FAFAFA', // Very slight contrast from pure white
    },
    inputArea: {
        padding: '16px 24px',
        backgroundColor: '#FFFFFF',
        borderTop: '1px solid #E5E7EB',
    }
};

export default ChatPage;