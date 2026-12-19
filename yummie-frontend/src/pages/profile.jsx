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
                    <div className='profile-info' >
                        <h2>{user?.username}</h2>
                        <h1>{`${user?.first_name || ''} ${user?.last_name || ''}`}</h1>

                        <p className='profile-bio'>
                            Food lover. Exploring new places and flavours
                        </p>
                    </div>

                </section>

                <section className='profile-stats'>
                    <div className='stats-menu'>
                        <button>...</button>
                    </div>

                    <div className='stats-list' >
                        <div>
                            <h1>0</h1>
                            <p>Posts</p>
                        </div>

                        <div>
                            <h1>0</h1>
                            <p>Followers</p>
                        </div>

                        <div>
                            <h1>0</h1>
                            <p>Following</p>
                        </div>
                    </div>

                </section>

            </div>


            <section className='profile-posts'>

                <div className='profile-tabs'>
                    <button>Posts</button>
                    <button>My YumIts</button>
                </div>

                <div className='posts-grid'>

                </div>
            </section>
        </div>
    );
}