import './Home.css'
import { Header } from '../../components/Header/Header'
import { Footer } from '../../components/Footer/Footer'
import { Route, Routes } from 'react-router-dom'
import { TaskInterface } from '../../components/TasksInterface/TasksInterface'


function Home() {
  return (
    <>
      <Header></Header>
      
      <main className='main'>
        <Routes>
          <Route path='/' element={<TaskInterface />}></Route>
          <Route path='/account' element={""}></Route>
        </Routes>
      </main>

      <Footer></Footer>
    </>
  )
}

export default Home
