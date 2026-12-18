export function Profile({ user }) {
    return (
        <div className='profile-page'>

            <div className='profile-top'>
                <h1>Profile-page</h1>
                {user && <p>{user.username}</p>}

                <section className='profile-header'>

                </section>

                <section className='profile-stats'>

                </section>

            </div>


            <section className='profile-posts'>

            </section>
        </div>
    );
}