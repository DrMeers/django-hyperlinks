// based on advlink code
{% load hyperlinks_tags %}
{% load url from future %}

(function() {
    tinymce.create('tinymce.plugins.DjangoHyperlinksPlugin', {
        init : function(ed, url) {
            this.editor = ed;

            // Register commands
            ed.addCommand('mceDjangoHyperlinks', function(ui, arg) {
                var se = ed.selection;
                var popup_url = '{% url "hyperlinks.views.choose_class" %}';
                // No selection and not in link
                if (se.isCollapsed() && !ed.dom.getParent(se.getNode(), 'A')){
                    if(arg){
                        //insert new link
                        popup_url = '{% url "new_hyperlink_base_url" %}' + arg + '/';
                    }
                    else return;
                }

                ed.windowManager.open({
                    file : popup_url,
                    width : 480,
                    height : 400,
                    inline : 1
                }, {
//                    plugin_url : '{% url "django_hyperlinks_tinymce.js" %}'
                });
            });

            // Register buttons
            ed.addButton('link', {
                title : 'Add/Edit link',
                cmd : 'mceDjangoHyperlinks'
            });

            ed.addShortcut('ctrl+k', 'Add/Edit link',
                           'mceDjangoHyperlinks');

            ed.onNodeChange.add(function(ed, cm, n, co) {
                cm.setDisabled('link', co && n.nodeName != 'A');
                cm.setActive('link', n.nodeName == 'A' && !n.name);
            });
        },

	    createControl: function(n, cm) {
	        switch (n) {
	        case 'linkbox':
		        var linkbox = cm.createListBox('linkbox', {
		            title : 'Insert link',
		            onselect : function(v) {
                        tinyMCE.execCommand('mceDjangoHyperlinks', false, v);
                        return false; // return to title
		            }
		        });
                {% get_hyperlink_classes as linkclasses %}
                {% for linkclass in linkclasses %}
		        linkbox.add('{{ linkclass.get_name }}',
                            '{{ linkclass.class_name }}');
		        {% endfor %}
		        return linkbox;
	        }
	        return null;
	    },
        getInfo : function() {
            return {
                longname : 'Django Hyperlinks',
                author : 'Simon Meers',
                authorurl : 'http://simonmeers.com',
                infourl : 'http://bitbucket.org/drmeers/django-hyperlinks/'
            };
        }
    });

    // Register plugin
    tinymce.PluginManager.add('django_hyperlinks',
                              tinymce.plugins.DjangoHyperlinksPlugin);
})();

