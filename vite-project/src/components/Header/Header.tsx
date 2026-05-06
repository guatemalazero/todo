import { Link, NavLink } from "react-router-dom"
import './Header.css'



export function Header() {
    return (
        <header className="site-header">
            <div className="container header-inner">
                <Link to={'/'} className="logo">TodoFlow</Link>

                <nav className="nav">
                    <NavLink
                        to={'/'}
                        className={({ isActive }) => {
                            return isActive ? 'active nav-link' : 'nav-link'
                        }}
                    >Просмотр задач</NavLink>

                    <NavLink
                        to={'/account'}
                        className={({ isActive }) => {
                            return isActive ? 'active nav-link' : 'nav-link'
                        }}
                    >Личный кабинет</NavLink>
                </nav>
            </div>
        </header>
    )
}