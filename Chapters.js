export default{
    template:`
    <div>
        <h2 class="my-2">Chapters!</h2>
        <div class="row border">
            <div class = "col-8 border" style="height: 750px; overflow-y: scroll" v-if="userData.roles && userData.roles.includes('Admin')">
                <h1 class="my-2">Explore Chapters</h1>
                <div v-for="c in chapters" class="card mt-2">
                    <div class="card-body bg-info-subtle text-info-emphasis">
                        <h5 class="card-title">{{c.name}}</h5>
                        <p class="card-text">{{c.description}}</p>
                        <router-link :to="{name: 'quizzes', params:{id: c.id}}" class="btn btn-info btn-sm">Check Quiz</router-link>
                        <router-link v-if="userData.roles && userData.roles.includes('Admin')" :to="{name: 'update_chapter', params:{id: c.id}}" class="btn btn-info btn-sm">Update</router-link>
                        <button v-if="userData.roles && userData.roles.includes('Admin')" @click="deleteChapter(c.id)" class="btn btn-danger btn-sm">Delete</button>
                    </div>
                </div>
            </div>
                <div class = "col-4 border" style="height: 750px" v-if="userData.roles && userData.roles.includes('Admin')">
                    <h2 class="my-2">Create Chapter</h2>
                    <div class="mb-3">
                        <label for="name" class="form-label">Name</label>
                        <input type="name" class="form-control" id="name" v-model="chapterData.name">
                    </div>
                    <div class="mb-3">
                        <label for="description" class="form-label">Description</label>
                        <textarea class="form-control" id="description" v-model="chapterData.description" rows="3"></textarea>
                    </div>
                    <div class="mb-3 text-end">
                        <button @click="createChapter" class="btn btn-primary">Create</button>
                    </div>
                </div>
                <div class style="height: 750px; overflow-y: scroll" v-if="userData.roles && userData.roles.includes('User')">
                    <h1 class="my-2">Explore Chapters</h1>
                    <div v-for="c in chapters" class="card mt-2">
                        <div class="card-body bg-info-subtle text-info-emphasis">
                        <h5 class="card-title">{{c.name}}</h5>
                        <p class="card-text">{{c.description}}</p>
                        <router-link :to="{name: 'quizzes', params:{id: c.id}}" class="btn btn-info btn-sm">Check Quiz</router-link>
                        </div>
                    </div>
                </div>
        </div>
    </div>
   `,
   data: function(){
    return {
        userData: '',
        chapters: null,
        chapterData: {
            name: '',
            description: ''
        }        
    }
   },
   mounted(){
    this.loadChapter()
    this.loadUser()
   },
   methods:{
        createChapter(){
            fetch( `/api/create_chapter`,{
                method: 'POST',
                headers:{
                    "Content-Type":"application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                },
                body:JSON.stringify({
                    ...this.chapterData,
                    subject_id: this.$route.params.id
                })
            })
            .then(response => response.json())
            .then(data=>{
                this.loadChapter()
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
        loadChapter(){
            fetch(`/api/chapters/${this.$route.params.id}`,{
                method: "GET",
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data => this.chapters = data)
        },
        deleteChapter(chapter_id){
            fetch(`/api/delete_chapter/${chapter_id}`,{
                method:'DELETE',
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data=> {
                alert(data.message);
                this.loadChapter();
            })            
        },
    }
}
   
