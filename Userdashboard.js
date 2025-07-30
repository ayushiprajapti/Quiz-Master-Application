export default{
    template:`
    <div>
        <h2 class="my-2">Welcome, {{userData.username}}!</h2>
        <nav class="navbar navbar-expand-lg bg-body-tertiary">
            <router-link class="btn btn-outline-primary my-2" to="/all_attempts">View Quiz Attempts</router-link>
        </nav>
        <div class="row border">
            <div class = "col-12 border" style="height: 750px; overflow-y: scroll">
                <h1 class="my-2">Explore Subjects</h1>
                <div v-for="s in subjects" class="card mt-2">
                    <div class="card-body bg-info-subtle text-info-emphasis">
                        <h5 class="card-title">{{s.name}}</h5>
                        <p class="card-text">{{s.description}}</p>
                        <router-link :to="{name: 'chapters', params:{id: s.id}}" class="btn btn-info btn-sm">Chapters</router-link>
                    </div>
                </div>
            </div>
        </div>
    </div>
   `,
   data: function(){
    return {
        userData: '',
        subjects: null,
        subjectData: {
            name: '',
            description: ''

        }        
    }
   },
   mounted(){
    this.loadSubject()
    this.loadUser()
   },
   methods:{
        loadUser(){
            fetch('/api/home', {
                method: "GET",
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data=> this.userData = data)
        },
        loadSubject(){
            fetch('/api/subject',{
                method: "GET",
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data=> this.subjects = data)
        }

    }
}
   
