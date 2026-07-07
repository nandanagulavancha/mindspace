export const getOrCreateUserId = () => {
    let userId = localStorage.getItem('userId');
    if (!userId) {
        userId = generateUserId();
        localStorage.setItem('userId', userId);
    }
    return userId;
}

const generateUserId = () => {
    return 'user_' + Math.random().toString(36).substr(2, 9);
}