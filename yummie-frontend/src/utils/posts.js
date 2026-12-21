
export async function getUserPosts(userId){
    const response = await fetch(
        `http://localhost:8000/api/posts/user/${userId}/`,
        {
            credentials:'include'
        }
    );

    if(!response.ok){
        throw new Error('Failed fetching users posts');
    }

    return await response.json()
}