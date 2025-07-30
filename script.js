import Home from './components/Home.js'
import Login from './components/Login.js'
import Register from './components/Register.js'
import Navbar from './components/Navbar.js'
import Footer from './components/Footer.js'
import Dashboard from './components/Dashboard.js'
import Updatesubjects from './components/Updatesubjects.js'
import Userdashboard from './components/Userdashboard.js'
import Chapters from './components/Chapters.js'
import Updatechapters from './components/Updatechapters.js'
import Quiz from './components/Quiz.js'
import Updatequiz from './components/Updatequiz.js'
import Questions from './components/Questions.js'
import Userquiz from './components/Userquiz.js' 
import Userscore from './components/Userscore.js'
import Allquiz from './components/Allquiz.js'
import ReportCard from './components/report.js'

const routes = [
    {path: '/', component: Home},
    {path: '/login', component: Login},
    {path: '/register', component: Register},
    {path: '/dashboard', component: Dashboard},
    {path: '/userdashboard', component: Userdashboard},
    {path: '/update_subject/:id', name:'update_subject',component: Updatesubjects},
    {path: '/update_chapter/:id', name:'update_chapter',component: Updatechapters},
    {path: '/chapters/:id', name:'chapters',component: Chapters},
    {path: '/quiz/:id', name: 'quizzes', component: Quiz},
    {path: '/update/:id', name:'update_quiz',component: Updatequiz},
    {path: '/questions/:id', name: 'questions', component: Questions},
    {path: '/userquiz', component: Userquiz},
    {path: '/view_score/:id', name: 'UserScore', component: Userscore},
    {path: '/all_attempts', name: 'all_attempt', component: Allquiz},
    {path: '/report_card/:quiz_id', name: 'report_card', component: ReportCard}
]

const router = new VueRouter({
    routes // routes: routes
})


const app = new Vue({
    el: "#app",
    router, // router: router
    template: `
    <div class="container">
        <nav-bar></nav-bar>
        <router-view></router-view>
        <foot></foot>
    </div>
    `,
    data: {
        section: "Frontend"
    },
    components:{
        "nav-bar": Navbar,  //bcz of hyphen there is the double qoute
        "foot" : Footer     //Not needed the hyphen but for uniformity
    }
})