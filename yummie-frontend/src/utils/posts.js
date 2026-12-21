import API_BASE_URL from './config'

export async function getUserPosts(userId){
    const response = await fetch(
        `${API_BASE_URL}/api/posts/user/${userId}/`,
        {
            credentials:'include'
        }
    );

    if(!response.ok){
        throw new Error('Failed fetching users posts');
    }

    return await response.json()
}