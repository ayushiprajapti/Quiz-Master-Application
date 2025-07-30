export default{
    template:`
    <div>
        <h2 class="my-2">Welcome, {{userData.username}}!</h2>
        <nav class="navbar navbar-expand-lg bg-body-tertiary">
            <router-link class="btn btn-warning my-2" to="/userquiz">Quizzes</router-link>
        </nav>
        <div class="row border">
            <div class = "col-8 border" style="height: 750px; overflow-y: scroll">
                <h1 class="my-2">Explore Subjects</h1>
                <div v-for="s in subjects" class="card mt-2">
                    <div class="card-body bg-info-subtle text-info-emphasis">
                        <h5 class="card-title">{{s.name}}</h5>
                        <p class="card-text">{{s.description}}</p>
                        <router-link v-if="userData.roles && userData.roles.includes('Admin')" :to="{name: 'update_subject', params:{id: s.id}}" class="btn btn-info btn-sm">Update</router-link>
                        <router-link :to="{name: 'chapters', params:{id: s.id}}" class="btn btn-info btn-sm">Chapters</router-link>
                        <button v-if="userData.roles && userData.roles.includes('Admin')"  @click="deleteSubject(s.id)" class="btn btn-danger btn-sm">Delete</button>
                    </div>
                </div>
            </div>
            <div class = "col-4 border" style="height: 750px;" v-if="userData.roles && userData.roles.includes('Admin')">
                <h2 class="my-2">Create Subject</h2>
                <div class="mb-3">
                    <label for="name" class="form-label">Name</label>
                    <input type="name" class="form-control" id="name" v-model="subjectData.name">
                </div>
                <div class="mb-3">
                    <label for="description" class="form-label">Description</label>
                    <textarea class="form-control" id="description" v-model="subjectData.description" rows="3"></textarea>
                </div>
                <div class="mb-3 text-end">
                    <button @click="createSubject" class="btn btn-primary">Create</button>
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
            description: '',
        }     
    }
   },
   mounted(){
    this.loadSubject()
    this.loadUser()
   },
   methods:{
        createSubject(){
            fetch('/api/create_subject',{
                method: 'POST',
                headers:{
                    "Content-Type":"application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                },
                body:JSON.stringify(this.subjectData)
            })
            .then(response => response.json())
            .then(data=>{
                this.loadSubject()
            })
        },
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
        },
        deleteSubject(subject_id){
            fetch(`/api/delete_subject/${subject_id}`,{
                method:'DELETE',
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data=> {
                alert(data.message);
                this.loadSubject();
            })            
        }
    }
}