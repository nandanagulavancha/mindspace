import React from 'react';

const Sidebar = ({ sessions, onSelectSession, activeSession, onNewSession }) => {
    return (
        <div style={{ width: '260px', backgroundColor: '#1F2937', color: 'white', padding: '20px', display: 'flex', flexDirection: 'column' }}>
            
            <button 
                onClick={onNewSession}
                style={{ padding: '10px', marginBottom: '20px', cursor: 'pointer', backgroundColor: '#374151', color: 'white', border: '1px solid #4B5563', borderRadius: '6px' }}
            >
                + New Chat
            </button>

            <div style={{ flex: 1, overflowY: 'auto' }}>
                {sessions && sessions.length > 0 ? (
                    sessions.map((session) => (
                        <div 
                            key={session.session_id}
                            onClick={() => onSelectSession(session.session_id)}
                            style={{
                                padding: '10px',
                                cursor: 'pointer',
                                borderRadius: '6px',
                                marginBottom: '5px',
                                backgroundColor: activeSession === session.session_id ? '#374151' : 'transparent'
                            }}
                        >
                            {/* Displaying a truncated session ID, or you could display a title if you save one in the DB later */}
                            {session.session_id.substring(0, 15)}...
                        </div>
                    ))
                ) : (
                    <div style={{ color: '#9CA3AF', fontSize: '0.9rem' }}>No previous sessions.</div>
                )}
            </div>
            
        </div>
    );
};

export default Sidebar;