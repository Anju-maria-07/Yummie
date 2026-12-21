import { useState, useEffect } from 'react';
import { getUserPosts } from '../utils/posts'
import { getUserProfile } from '../utils/users';
import './profile.css'

function PostCarousel({ post }) {
    const [currentIndex, setCurrentIndex] = useState(0);

    const mediaFiles = [...(post.media || [])].sort(
        (a, b) => a.order - b.order
    )

    function handleScroll(event) {

        const container = event.currentTarget;

        const index = Math.round(
            container.scrollLeft / container.clientWidth
        )

        setCurrentIndex(index);
    }

    return (
        <div className='post-tile'>

            {mediaFiles.length > 0 ? (
                <>

                    <div className='post-carousel'
                        onScroll={handleScroll}
                    >
                        {mediaFiles.map(item => (

                            <div className='post-slide'
                                key={item.id}
                            >
                                {item.media_type === 'image' && (
                                    <img
                                        src={item.file}
                                        alt={post.dish_name}
                                    />
                                )}

                                {item.media_type === 'video' && (
                                    <video
                                        src={item.file}
                                        controls
                                        playsInline
                                    />
                                )}

                            </div>
                        ))}

                    </div>

                    {mediaFiles.length > 1 && (
                        <span className='media-counter'>
                            {currentIndex + 1}/{mediaFiles.length}
                        </span>
                    )}
                </>
            )
                : (

                    <div className='no-media'>
                        <p>No media available</p>
                    </div>

                )}
        </div>
    )
}

export function Profile({ user }) {
    const [activeTab, setActiveTab] = useState('posts');
    const [posts, setPosts] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');
    const [profile, setProfile] = useState(null)
    const [profileError, setProfileError] = useState('')


    useEffect(() => {

        if (!user?.id) return;

        async function fetchUserPosts() {

            try {
                setLoading(true);
                setError('');

                const data = await getUserPosts(user.id);

                setPosts(data.results || data);
            }
            catch (error) {
                setError(error.message)
            }
            finally {
                setLoading(false);
            }
        }

        fetchUserPosts();
    }, [user?.id]);

    useEffect(() => {

        if (!user?.id) return;

        async function fetchUserProfile() {

            try {
                setProfileError('');
                const data = await getUserProfile(user.id);
                
                setProfile(data);
            }
            catch (error) {
                setProfileError(error.message);

            }

        }
        fetchUserProfile();
    }, [user?.id]);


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

                    </div>

                    <p className='profile-bio'>
                        Food lover. Exploring new places and flavours
                    </p>
                </section>

                <section className='profile-stats'>

                    <div className='stats-list' >
                        <div>
                            <h1>{posts.length}</h1>
                            <p>Posts</p>
                        </div>

                        <div>
                            <h1>{profile?.followers_count ?? 0}</h1>
                            <p>Followers</p>
                        </div>

                        <div>
                            <h1>{profile?.following_count ?? 0}</h1>
                            <p>Following</p>
                        </div>
                    </div>

                    <div className='stats-menu'>
                        <button>...</button>
                    </div>

                </section>

            </div>


            <section className='profile-posts'>

                <div className='profile-tabs'>
                    <button
                        className={activeTab === 'posts' ? 'active' : ''}
                        onClick={() => setActiveTab('posts')}>
                        Posts
                    </button>
                    <button
                        className={activeTab === 'bytes' ? 'active' : ''}
                        onClick={() => setActiveTab('bytes')} >
                        bytes
                    </button>
                    <button
                        className={activeTab === 'yumits' ? 'active' : ''}
                        onClick={() => setActiveTab('yumits')} >
                        My YumIts
                    </button>
                </div>

                <div className='posts-grid'>
                    {activeTab === 'posts' && (
                        <>
                            {loading && (
                                <p>Loading posts...</p>
                            )}

                            {error && (
                                <p>{error}</p>
                            )}

                            {!loading && !error && posts.length === 0 && (
                                <p>No posts yet.</p>
                            )}

                            {!loading && !error && posts.map(post => (

                                <PostCarousel
                                    post={post}
                                    key={post.id}
                                />

                            ))}

                        </>

                    )}

                    {activeTab === 'bytes' && (
                        <p>your bytes will appear here</p>
                    )}
                    {activeTab === 'yumits' && (
                        <p>Your yumits will appear here</p>
                    )
                    }
                </div>
            </section>
        </div>
    );
}