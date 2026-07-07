import React , { useState, useEffect, useRef } from 'react';
import ChatBubble from './chatbubble';

const ChatWindow = ({messages, loading}) => {
    const bottomRef = useRef(null);
    useEffect(() => {
        bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
    },[messages,loading]);
    
    return (
        <div
        style={{
            flex: 1,
            overflowY: 'auto',
            padding: '12px',
            backgroundColor: '#F9F9F9',
        }}>
            {messages.map((msg, index) => (
                <ChatBubble 
                    key={index} 
                    message={msg.text} 
                    sender={msg.sender} 
                />
            ))}
            {loading && (
                <div style={{ marginTop: "10px", color: "#888", fontSize: "13px" }}>
                AI is thinking...
                </div>
            )}
            <div ref={bottomRef} />
        </div>
    )
}

export default ChatWindow
