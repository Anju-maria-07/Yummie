import './profile.css'

export function Profile({ user }) {
    return (
        <div className='profile-page'>

            <div className='profile-top'>


                <section className='profile-header'>

                    <div className='profile-picture'>
                        {user?.profile_picture ? (
                            <img src={user.profile_picture} alt='profile-pic' />
                        ) : (
                            <span>
                                {user?.username?.charAt(0).toUpperCase()}
                            </span>
                        )
                        }
                    </div>
                    <div>
                        <h2>{user?.username}</h2>
                        <h1>{`${user?.first_name || ''} ${user?.last_name || ''}`}</h1>
                    </div>

                    <p className='profile-bio'>
                        Food lover. Exploring new places and flavours
                    </p>
                </section>

                <section className='profile-stats'>

                </section>

            </div>


            <section className='profile-posts'>

            </section>
        </div>
    );
}