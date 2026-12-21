import API_BASE_URL from './config'

export async function getUserProfile(userId){

    const response = await fetch(
        `${API_BASE_URL}/api/users/profile/${userId}/`,
        {
            credentials:'include'
        }
    );

    if(!response.ok){
        throw new Error('Failed to fetch users profile.')
    }

    return await response.json();

}