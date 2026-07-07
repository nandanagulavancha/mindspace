import React from 'react'

const ChatBubble = ({ message, sender }) => {
    const isUser = sender === 'user';

    return (
        <div
        style={{
            display: 'flex',
            justifyContent: isUser ? 'flex-end' : 'flex-start',
            marginBottom: '12px',
        }}>
            <div
            style={{
                maxWidth: "75%",
                padding: "12px 14px",
                borderRadius: "18px",
                backgroundColor: isUser ? "#DCF8C6" : "#FFFFFF",
                border: isUser ? "none" : "1px solid #E5E5E5",
                boxShadow: "0 1px 2px rgba(0,0,0,0.08)",
                fontSize: "14px",
                lineHeight: "1.5",
                whiteSpace: "pre-wrap",
        }}>
            {message}
            </div>
        </div>
    )
}

export default ChatBubble