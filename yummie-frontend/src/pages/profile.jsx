import { useState , useEffect} from 'react';
import {getUserPosts} from '../utils/posts'
import './profile.css'

export function Profile({ user }) {
    const [activeTab, setActiveTab] = useState('posts');
    const [posts, setPosts] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');


    useEffect(() => {

        if(!user?.id) return;

        async function fetchUserPosts(){
            
            try{
                setLoading(true);
                setError('');

                const data= await getUserPosts(user.id);
                setPosts(data.results || data);
            }
            catch(error){
                setError(error.message)
            }
            finally{
                setLoading(false);
            }
        }

        fetchUserPosts();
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
                 {activeTab === 'posts' &&(
                    <div className='post-tile'> 
                        <img src='/images/food-post/chicken-hyderabadi-biryani-01.jpg'
                        alt='Chicken Hydrabadi Biriyani' />
                    </div>
                 )}
                 {activeTab === 'bytes' &&(
                    <p>your bytes will appear here</p>
                 )}
                 {activeTab === 'yumits' &&(
                    <p>Your yumits will appear here</p>
                 )
                 }
                </div>
            </section>
        </div>
    );
}