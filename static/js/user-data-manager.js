// Minimal user-data-manager used in dev to sync localStorage user state
console.log('user-data-manager loaded');

(function(window){
	const mgr = {
		setCurrentUserFromLocalStorage(){
			try{
				const s = localStorage.getItem('googleUser');
				if(!s) return null;
				const user = JSON.parse(s);
				window.currentLocalUser = user;
				return user;
			}catch(e){ return null; }
		},
		getCurrent(){ return window.currentLocalUser || null; }
	};

	window.userDataManager = mgr;
})(window);
