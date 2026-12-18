export function Profile({user}){
    return(
        <div className='profile-page'>
            <h1>Profile-page</h1>
            {user && <p>{user.username}</p>}
        </div>
    );
}