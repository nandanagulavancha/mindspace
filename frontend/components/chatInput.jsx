import React, { useState } from 'react';

const ChatInput = ({onsend,loading}) => {
    const [input, setInput] = useState('');

    const handleSend = () =>{
        if (!input.trim()) return;
        onsend(input);
        setInput('');
    }

    const handleKeyPress = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSend();
        }
    }

    return (
        <div
        style ={{
            display: 'flex',
            padding: '12px',
            borderTop: '1px solid #E5E5E5',
            backgroundColor: '#F9F9F9',
        }}>
            <input 
            placeholder="Type your message..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={handleKeyPress}
            disabled={loading}
            style = {{
                flex: 1,
                padding: '10px 14px',
                borderRadius: '18px',
                border: '1px solid #E5E5E5',
                fontSize: '14px',
                lineHeight: '1.5',
                resize: 'none',
            }}/>

            <button
            onClick={handleSend}
            disabled={loading}
            style={{
                marginLeft: '8px',
                padding: '10px 14px',
                borderRadius: '18px',
                backgroundColor: '#007BFF',
                color: '#FFFFFF',
                border: 'none',
                cursor: 'pointer',
                fontSize: '14px',
            }}>
            Send

            </button>
        </div>
    )
}

export default ChatInput;